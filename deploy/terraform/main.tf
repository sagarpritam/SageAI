terraform {
  required_version = ">= 1.5.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.20"
    }
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.40"
    }
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.28"
    }
    helm = {
      source  = "hashicorp/helm"
      version = "~> 2.12"
    }
  }
}

# -----------------------------------------------------------------------------
# GOOGLE CLOUD PLATFORM (PRIMARY TIER: GKE SOVEREIGN CLUSTER)
# -----------------------------------------------------------------------------
provider "google" {
  project = var.gcp_project_id
  region  = var.gcp_primary_region
}

resource "google_compute_network" "sageai_vpc" {
  name                    = "sageai-${var.environment}-vpc"
  auto_create_subnetworks = false
}

resource "google_compute_subnetwork" "gke_subnet" {
  name                     = "sageai-${var.environment}-gke-subnet"
  ip_cidr_range            = "10.10.0.0/20"
  region                   = var.gcp_primary_region
  network                  = google_compute_network.sageai_vpc.id
  private_ip_google_access = true

  secondary_ip_range {
    range_name    = "pod-ranges"
    ip_cidr_range = "10.20.0.0/16"
  }

  secondary_ip_range {
    range_name    = "service-ranges"
    ip_cidr_range = "10.30.0.0/20"
  }
}

resource "google_container_cluster" "primary" {
  name     = "sageai-${var.environment}-gke"
  location = var.gcp_primary_region

  network    = google_compute_network.sageai_vpc.id
  subnetwork = google_compute_subnetwork.gke_subnet.id

  remove_default_node_pool = true
  initial_node_count       = 1

  ip_allocation_policy {
    cluster_secondary_range_name  = "pod-ranges"
    services_secondary_range_name = "service-ranges"
  }

  private_cluster_config {
    enable_private_nodes    = true
    enable_private_endpoint = false
    master_ipv4_cidr_block  = "172.16.0.0/28"
  }

  workload_identity_config {
    workload_pool = "${var.gcp_project_id}.svc.id.goog"
  }

  release_channel {
    channel = "REGULAR"
  }
}

resource "google_container_node_pool" "primary_nodes" {
  name       = "sageai-compute-pool"
  location   = var.gcp_primary_region
  cluster    = google_container_cluster.primary.name
  node_count = var.gke_min_nodes

  autoscaling {
    min_node_count = var.gke_min_nodes
    max_node_count = var.gke_max_nodes
  }

  node_config {
    machine_type = var.gke_node_machine_type
    disk_size_gb = 100
    disk_type    = "pd-ssd"

    oauth_scopes = [
      "https://www.googleapis.com/auth/cloud-platform"
    ]

    shielded_instance_config {
      enable_secure_boot          = true
      enable_integrity_monitoring = true
    }

    labels = {
      workload    = "sageai-sovereign-ai"
      environment = var.environment
    }

    metadata = {
      disable-legacy-endpoints = "true"
    }
  }
}

# -----------------------------------------------------------------------------
# AMAZON WEB SERVICES (SECONDARY TIER: EKS REDUNDANT CLUSTER)
# -----------------------------------------------------------------------------
provider "aws" {
  region = var.aws_region
}

resource "aws_vpc" "sageai_aws_vpc" {
  cidr_block           = "10.40.0.0/16"
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name        = "sageai-${var.environment}-aws-vpc"
    Environment = var.environment
  }
}

resource "aws_subnet" "eks_subnet_a" {
  vpc_id            = aws_vpc.sageai_aws_vpc.id
  cidr_block        = "10.40.1.0/24"
  availability_zone = "${var.aws_region}a"

  tags = {
    Name                                        = "sageai-eks-subnet-a"
    "kubernetes.io/cluster/sageai-${var.environment}-eks" = "shared"
  }
}

resource "aws_subnet" "eks_subnet_b" {
  vpc_id            = aws_vpc.sageai_aws_vpc.id
  cidr_block        = "10.40.2.0/24"
  availability_zone = "${var.aws_region}b"

  tags = {
    Name                                        = "sageai-eks-subnet-b"
    "kubernetes.io/cluster/sageai-${var.environment}-eks" = "shared"
  }
}

resource "aws_iam_role" "eks_cluster_role" {
  name = "sageai-${var.environment}-eks-cluster-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action    = "sts:AssumeRole"
        Effect    = "Allow"
        Principal = { Service = "eks.amazonaws.com" }
      }
    ]
  })
}

resource "aws_iam_role" "eks_node_role" {
  name = "sageai-${var.environment}-eks-node-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action    = "sts:AssumeRole"
        Effect    = "Allow"
        Principal = { Service = "ec2.amazonaws.com" }
      }
    ]
  })
}

resource "aws_eks_cluster" "redundant" {
  name     = "sageai-${var.environment}-eks"
  role_arn = aws_iam_role.eks_cluster_role.arn

  vpc_config {
    subnet_ids              = [aws_subnet.eks_subnet_a.id, aws_subnet.eks_subnet_b.id]
    endpoint_private_access = true
    endpoint_public_access  = true
  }

  tags = {
    Environment = var.environment
    Compliance  = "FedRAMP-High"
  }
}

resource "aws_eks_node_group" "workers" {
  cluster_name    = aws_eks_cluster.redundant.name
  node_group_name = "sageai-worker-nodes"
  node_role_arn   = aws_iam_role.eks_node_role.arn
  subnet_ids      = [aws_subnet.eks_subnet_a.id, aws_subnet.eks_subnet_b.id]

  scaling_config {
    desired_size = 2
    max_size     = 6
    min_size     = 2
  }

  instance_types = ["m6i.xlarge"]

  tags = {
    Environment = var.environment
    Workload    = "sageai-sovereign-ai"
  }
}

# -----------------------------------------------------------------------------
# HELM RELEASE: SAGEAI ENTERPRISE PLATFORM
# -----------------------------------------------------------------------------
provider "helm" {
  kubernetes {
    host                   = "https://${google_container_cluster.primary.endpoint}"
    token                  = "placeholder-auth-token"
    cluster_ca_certificate = base64decode(google_container_cluster.primary.master_auth[0].cluster_ca_certificate)
  }
}

resource "helm_release" "sageai" {
  name             = "sageai"
  chart            = "${path.module}/../helm/sageai"
  namespace        = "sageai-production"
  create_namespace = true
  wait             = false

  values = [
    file("${path.module}/../helm/sageai/values.yaml")
  ]

  depends_on = [
    google_container_node_pool.primary_nodes
  ]
}


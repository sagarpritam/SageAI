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


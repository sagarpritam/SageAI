variable "gcp_project_id" {
  description = "GCP Project ID for primary GKE deployment"
  type        = string
  default     = "sageai-production-gcp"
}

variable "gcp_primary_region" {
  description = "Primary region for sovereign GKE cluster"
  type        = string
  default     = "us-central1"
}

variable "aws_region" {
  description = "AWS Region for redundant EKS cluster"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Target deployment tier"
  type        = string
  default     = "production"
}

variable "gke_node_machine_type" {
  description = "Compute engine machine type for sovereign GKE nodes"
  type        = string
  default     = "c3-standard-8"
}

variable "gke_min_nodes" {
  description = "Minimum node pool size per zone"
  type        = number
  default     = 3
}

variable "gke_max_nodes" {
  description = "Maximum node pool size per zone"
  type        = number
  default     = 10
}

variable "enable_pqc_istio_mesh" {
  description = "Flag to enforce Quantum-Resistant FIPS 203/204 mutual TLS in Istio mesh"
  type        = bool
  default     = true
}


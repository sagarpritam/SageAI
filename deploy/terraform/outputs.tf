output "gke_cluster_name" {
  description = "Primary GKE sovereign cluster name"
  value       = google_container_cluster.primary.name
}

output "gke_cluster_endpoint" {
  description = "GKE Master control plane endpoint"
  value       = google_container_cluster.primary.endpoint
}

output "vpc_network_name" {
  description = "VPC network created for sovereign zero-trust traffic"
  value       = google_compute_network.sageai_vpc.name
}

output "helm_release_status" {
  description = "Status of SageAI sovereign Helm release"
  value       = helm_release.sageai.status
}


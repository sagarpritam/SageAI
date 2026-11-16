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

output "eks_cluster_name" {
  description = "Secondary AWS EKS redundant cluster name"
  value       = aws_eks_cluster.redundant.name
}

output "eks_cluster_endpoint" {
  description = "AWS EKS Control plane endpoint"
  value       = aws_eks_cluster.redundant.endpoint
}

output "eks_cluster_arn" {
  description = "AWS EKS Cluster ARN"
  value       = aws_eks_cluster.redundant.arn
}


# SageAI Multi-Cloud Staging Environment Configuration
environment           = "staging"
gcp_project_id        = "sageai-staging-gcp"
gcp_primary_region    = "us-central1"
aws_region            = "us-east-1"
gke_node_machine_type = "e2-standard-4"
gke_min_nodes         = 2
gke_max_nodes         = 4
enable_pqc_istio_mesh = true

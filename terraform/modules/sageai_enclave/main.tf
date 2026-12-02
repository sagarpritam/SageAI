terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

resource "aws_kms_key" "sageai_enclave" {
  description             = "Customer-managed KMS key for SageAI RDS, Redis, and Audit Chain envelopes"
  deletion_window_in_days = 30
  enable_key_rotation     = true
  tags                    = var.tags
}

resource "aws_security_group" "sageai_data_plane" {
  name        = "${var.prefix}-data-plane-sg"
  description = "Restrict Postgres and Redis ingress strictly to private SageAI runtime CIDR"
  vpc_id      = var.vpc_id

  ingress {
    description = "PostgreSQL TLS from private workload subnet"
    from_port   = 5432
    to_port     = 5432
    protocol    = "tcp"
    cidr_blocks = var.private_subnet_cidrs
  }

  ingress {
    description = "Redis TLS from private workload subnet"
    from_port   = 6379
    to_port     = 6379
    protocol    = "tcp"
    cidr_blocks = var.private_subnet_cidrs
  }

  tags = var.tags
}

resource "aws_db_instance" "sageai_postgres" {
  identifier                 = "${var.prefix}-postgres"
  engine                     = "postgres"
  engine_version             = "16.4"
  instance_class             = var.db_instance_class
  allocated_storage          = 50
  storage_encrypted          = true
  kms_key_id                 = aws_kms_key.sageai_enclave.arn
  db_name                    = "sageai"
  username                   = var.db_username
  manage_master_user_password = true
  vpc_security_group_ids     = [aws_security_group.sageai_data_plane.id]
  db_subnet_group_name       = var.db_subnet_group_name
  publicly_accessible        = false
  backup_retention_period    = 30
  deletion_protection        = true
  tags                       = var.tags
}

resource "aws_elasticache_replication_group" "sageai_redis" {
  replication_group_id       = "${var.prefix}-redis"
  description                = "SageAI rate-limit, Celery broker, and session store"
  node_type                  = var.redis_node_type
  num_cache_clusters         = 2
  port                       = 6379
  at_rest_encryption_enabled = true
  transit_encryption_enabled = true
  kms_key_id                 = aws_kms_key.sageai_enclave.arn
  security_group_ids         = [aws_security_group.sageai_data_plane.id]
  subnet_group_name          = var.redis_subnet_group_name
  tags                       = var.tags
}

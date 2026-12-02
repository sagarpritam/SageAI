output "kms_key_arn" {
  value       = aws_kms_key.sageai_enclave.arn
  description = "Customer-managed KMS key ARN"
}

output "postgres_endpoint" {
  value       = aws_db_instance.sageai_postgres.endpoint
  description = "Private encrypted PostgreSQL endpoint"
}

output "redis_primary_endpoint" {
  value       = aws_elasticache_replication_group.sageai_redis.primary_endpoint_address
  description = "Private encrypted Redis endpoint"
}

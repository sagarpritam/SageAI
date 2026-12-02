variable "prefix" {
  type        = string
  default     = "sageai-prod"
  description = "Resource name prefix"
}

variable "vpc_id" {
  type        = string
  description = "Private VPC ID for SageAI zero-trust deployment"
}

variable "private_subnet_cidrs" {
  type        = list(string)
  description = "CIDR blocks allowed to reach SageAI Postgres and Redis"
}

variable "db_subnet_group_name" {
  type        = string
  description = "Private RDS subnet group name"
}

variable "redis_subnet_group_name" {
  type        = string
  description = "Private ElastiCache subnet group name"
}

variable "db_instance_class" {
  type    = string
  default = "db.r6g.large"
}

variable "db_username" {
  type    = string
  default = "sageai_admin"
}

variable "redis_node_type" {
  type    = string
  default = "cache.r6g.large"
}

variable "tags" {
  type = map(string)
  default = {
    Product     = "SageAI"
    Compliance  = "SOC2-Type1"
    ZeroEgress  = "true"
  }
}

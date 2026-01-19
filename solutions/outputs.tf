# Outputs - SOLUTION
# ==================

output "environment" {
  description = "Current environment (workspace)"
  value       = terraform.workspace
}

output "instance_ids" {
  description = "IDs of all EC2 instances"
  value       = aws_instance.web[*].id
}

output "instance_public_ips" {
  description = "Public IPs of all EC2 instances"
  value       = aws_instance.web[*].public_ip
}

output "instance_private_ips" {
  description = "Private IPs of all EC2 instances"
  value       = aws_instance.web[*].private_ip
}

output "security_group_id" {
  description = "ID of the security group"
  value       = aws_security_group.web.id
}

output "environment_summary" {
  description = "Summary of environment configuration"
  value = {
    environment    = terraform.workspace
    instance_type  = var.instance_types[terraform.workspace]
    instance_count = var.instance_counts[terraform.workspace]
    monitoring     = var.enable_monitoring[terraform.workspace]
    instances      = [for i in aws_instance.web : {
      id         = i.id
      private_ip = i.private_ip
      public_ip  = i.public_ip
    }]
  }
}

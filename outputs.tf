# Outputs
# =======
# Output environment-specific information.
#
# TODO: Create outputs that show workspace-specific data.

# TODO: Output the current environment
# output "environment" {
#   description = "Current environment (workspace)"
#   value       = terraform.workspace
# }

# TODO: Output instance IDs
# Hint: Use aws_instance.web[*].id for a list of all instance IDs
#
# output "instance_ids" {
#   description = "IDs of all EC2 instances"
#   value       = ???
# }

# TODO: Output instance public IPs (if available)
# output "instance_public_ips" {
#   description = "Public IPs of all EC2 instances"
#   value       = ???
# }

# TODO: Output instance private IPs
# output "instance_private_ips" {
#   description = "Private IPs of all EC2 instances"
#   value       = ???
# }

# TODO: Output environment summary
# output "environment_summary" {
#   description = "Summary of environment configuration"
#   value = {
#     environment    = terraform.workspace
#     instance_type  = var.instance_types[terraform.workspace]
#     instance_count = var.instance_counts[terraform.workspace]
#     monitoring     = var.enable_monitoring[terraform.workspace]
#   }
# }

# TODO: Output security group ID
# output "security_group_id" {
#   description = "ID of the security group"
#   value       = ???
# }

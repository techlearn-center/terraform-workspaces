# Variables for Multi-Environment Configuration
# ==============================================
# Define variables that change based on the environment (workspace).
#
# TODO: Create map variables for:
# - instance_types: Different EC2 sizes per environment
# - instance_counts: Different number of instances per environment
# - enable_monitoring: Whether to enable detailed monitoring

variable "aws_region" {
  description = "AWS region for resources"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Name of the project for resource tagging"
  type        = string
  default     = "workspaces-demo"
}

# TODO: Create instance_types variable
# Hint: Use a map(string) with keys: dev, staging, prod
# Example values: t2.micro, t2.small, t2.large
#
# variable "instance_types" {
#   description = "EC2 instance types per environment"
#   type        = map(string)
#   default = {
#     dev     = "???"
#     staging = "???"
#     prod    = "???"
#   }
# }

# TODO: Create instance_counts variable
# Hint: Use a map(number) with keys: dev, staging, prod
# Example values: 1, 2, 3
#
# variable "instance_counts" {
#   description = "Number of EC2 instances per environment"
#   type        = map(number)
#   default = {
#     dev     = ???
#     staging = ???
#     prod    = ???
#   }
# }

# TODO: Create enable_monitoring variable
# Hint: Use a map(bool) with keys: dev, staging, prod
# Dev probably doesn't need monitoring, prod definitely does!
#
# variable "enable_monitoring" {
#   description = "Enable detailed monitoring per environment"
#   type        = map(bool)
#   default = {
#     dev     = ???
#     staging = ???
#     prod    = ???
#   }
# }

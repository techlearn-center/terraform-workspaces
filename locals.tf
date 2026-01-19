# Local Values for Environment Configuration
# ===========================================
# Use locals to organize environment-specific settings.
#
# TODO: Create a locals block that consolidates environment configuration.
# This makes your code cleaner and more maintainable.

# TODO: Create locals block
# Hint: You can reference terraform.workspace to get the current environment
#
# locals {
#   # Current environment name
#   environment = terraform.workspace
#
#   # Common tags for all resources
#   common_tags = {
#     Project     = var.project_name
#     Environment = terraform.workspace
#     ManagedBy   = "terraform"
#   }
#
#   # Environment-specific configuration
#   env_config = {
#     dev = {
#       instance_type     = "t2.micro"
#       instance_count    = 1
#       enable_monitoring = false
#       log_level         = "debug"
#     }
#     staging = {
#       instance_type     = "t2.small"
#       instance_count    = 2
#       enable_monitoring = true
#       log_level         = "info"
#     }
#     prod = {
#       instance_type     = "t2.large"
#       instance_count    = 3
#       enable_monitoring = true
#       log_level         = "warn"
#     }
#   }
#
#   # Get current environment's config
#   current = local.env_config[terraform.workspace]
# }

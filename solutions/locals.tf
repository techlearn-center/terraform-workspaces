# Local Values - SOLUTION
# =======================

locals {
  # Current environment name
  environment = terraform.workspace

  # Common tags for all resources
  common_tags = {
    Project     = var.project_name
    Environment = terraform.workspace
    ManagedBy   = "terraform"
  }

  # Environment-specific configuration (alternative approach)
  env_config = {
    dev = {
      instance_type     = "t2.micro"
      instance_count    = 1
      enable_monitoring = false
      log_level         = "debug"
    }
    staging = {
      instance_type     = "t2.small"
      instance_count    = 2
      enable_monitoring = true
      log_level         = "info"
    }
    prod = {
      instance_type     = "t2.large"
      instance_count    = 3
      enable_monitoring = true
      log_level         = "warn"
    }
  }

  # Get current environment's config
  current = local.env_config[terraform.workspace]
}

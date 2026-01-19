# Provider Configuration
# ======================
# Configure the AWS provider for LocalStack or real AWS.
#
# TODO: Uncomment and configure the AWS provider below.
# For LocalStack, keep the endpoints configuration.
# For real AWS, remove the endpoints and use your AWS credentials.

terraform {
  required_version = ">= 1.0.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

# TODO: Configure the AWS provider
# Hint: For LocalStack, you need custom endpoints
# For real AWS, just set the region

# provider "aws" {
#   region = var.aws_region
#
#   # LocalStack configuration (remove for real AWS)
#   access_key = "test"
#   secret_key = "test"
#
#   endpoints {
#     ec2 = "http://localhost:4566"
#     iam = "http://localhost:4566"
#     s3  = "http://localhost:4566"
#     sts = "http://localhost:4566"
#   }
#
#   skip_credentials_validation = true
#   skip_metadata_api_check     = true
#   skip_requesting_account_id  = true
# }

# EC2 Instance Configuration
# ==========================
# Create EC2 instances that scale based on the current workspace.
#
# TODO: Create EC2 instances using workspace-aware configuration.

# Data source to get the latest Amazon Linux 2 AMI
# (This is provided for you)
data "aws_ami" "amazon_linux" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["amzn2-ami-hvm-*-x86_64-gp2"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

# TODO: Create EC2 instances
# Requirements:
# 1. Use count to create different numbers per environment
# 2. Use terraform.workspace or your locals to set instance_type
# 3. Tag with Name including environment and index
# 4. Tag with Environment = terraform.workspace
# 5. Reference the security group you'll create in security.tf
#
# Hints:
# - count = var.instance_counts[terraform.workspace]
# - instance_type = var.instance_types[terraform.workspace]
# - Name = "web-${terraform.workspace}-${count.index + 1}"
#
# resource "aws_instance" "web" {
#   count = ???
#
#   ami           = data.aws_ami.amazon_linux.id
#   instance_type = ???
#   monitoring    = ???
#
#   vpc_security_group_ids = [aws_security_group.web.id]
#
#   tags = {
#     Name        = ???
#     Environment = ???
#     ManagedBy   = "terraform"
#   }
# }

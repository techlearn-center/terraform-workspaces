# Security Group Configuration
# ============================
# Create a security group that allows SSH and HTTP access.
#
# TODO: Create a security group for the web servers.

# TODO: Create security group
# Requirements:
# 1. Name should include the environment (terraform.workspace)
# 2. Allow SSH (port 22) from anywhere (for demo purposes)
# 3. Allow HTTP (port 80) from anywhere
# 4. Allow all outbound traffic
# 5. Tag with Environment
#
# resource "aws_security_group" "web" {
#   name        = "web-sg-${terraform.workspace}"
#   description = "Security group for web servers in ${terraform.workspace}"
#
#   # SSH access
#   ingress {
#     description = "SSH"
#     from_port   = ???
#     to_port     = ???
#     protocol    = "tcp"
#     cidr_blocks = ["0.0.0.0/0"]
#   }
#
#   # HTTP access
#   ingress {
#     description = "HTTP"
#     from_port   = ???
#     to_port     = ???
#     protocol    = "tcp"
#     cidr_blocks = ["0.0.0.0/0"]
#   }
#
#   # Outbound traffic
#   egress {
#     from_port   = 0
#     to_port     = 0
#     protocol    = "-1"
#     cidr_blocks = ["0.0.0.0/0"]
#   }
#
#   tags = {
#     Name        = "web-sg-${terraform.workspace}"
#     Environment = terraform.workspace
#     ManagedBy   = "terraform"
#   }
# }

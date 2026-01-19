# Variables - SOLUTION
# ====================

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

# Instance types per environment
variable "instance_types" {
  description = "EC2 instance types per environment"
  type        = map(string)
  default = {
    dev     = "t2.micro"
    staging = "t2.small"
    prod    = "t2.large"
  }
}

# Instance counts per environment
variable "instance_counts" {
  description = "Number of EC2 instances per environment"
  type        = map(number)
  default = {
    dev     = 1
    staging = 2
    prod    = 3
  }
}

# Monitoring settings per environment
variable "enable_monitoring" {
  description = "Enable detailed monitoring per environment"
  type        = map(bool)
  default = {
    dev     = false
    staging = true
    prod    = true
  }
}

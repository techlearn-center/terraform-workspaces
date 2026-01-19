# EC2 Instances - SOLUTION
# ========================

# Data source for latest Amazon Linux 2 AMI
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

# EC2 instances - count based on workspace
resource "aws_instance" "web" {
  count = var.instance_counts[terraform.workspace]

  ami           = data.aws_ami.amazon_linux.id
  instance_type = var.instance_types[terraform.workspace]
  monitoring    = var.enable_monitoring[terraform.workspace]

  vpc_security_group_ids = [aws_security_group.web.id]

  # User data script to install a simple web server
  user_data = <<-EOF
    #!/bin/bash
    yum update -y
    yum install -y httpd
    systemctl start httpd
    systemctl enable httpd
    echo "<h1>Hello from ${terraform.workspace} - Instance ${count.index + 1}</h1>" > /var/www/html/index.html
  EOF

  tags = merge(local.common_tags, {
    Name = "web-${terraform.workspace}-${count.index + 1}"
  })
}


# Get default VPC
data "aws_vpc" "default" {
  default = true
}

# Get an available subnet in default VPC
data "aws_subnet" "default" {
  filter {
    name   = "vpc-id"
    values = [data.aws_vpc.default.id]
  }

  availability_zone = "ap-south-1a"
}

# Find latest Amazon Linux 2023 AMI
data "aws_ami" "amazon_linux" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["al2023-ami-2023.*-x86_64"]
  }

  filter {
    name   = "architecture"
    values = ["x86_64"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

# Get existing security group
data "aws_security_group" "cdcp" {
  name   = var.security_group_name
  vpc_id = data.aws_vpc.default.id
}

# Create EC2 instance
resource "aws_instance" "terraform_ec2" {

  ami           = data.aws_ami.amazon_linux.id
  instance_type = var.instance_type

  key_name = var.key_name

  subnet_id = data.aws_subnet.default.id

  vpc_security_group_ids = [
    data.aws_security_group.cdcp.id
  ]

  associate_public_ip_address = true

  # Install Terraform using user data
  user_data = <<-EOF
    #!/bin/bash

    dnf update -y

    dnf install -y yum-utils

    yum-config-manager --add-repo \
    https://rpm.releases.hashicorp.com/AmazonLinux/hashicorp.repo

    dnf install -y terraform

    terraform --version > /var/log/terraform-install.log 2>&1
  EOF

  tags = {
    Name        = "Terraform-EC2"
    Environment = "Dev"
  }
}

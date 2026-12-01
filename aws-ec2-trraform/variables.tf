
variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "ap-south-1"
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t2.micro"
}

variable "key_name" {
  description = "Existing EC2 key pair"
  type        = string
  default     = "Nov_VPC4"
}

variable "security_group_name" {
  description = "Existing security group"
  type        = string
  default     = "CDCP_Full_Traffic"
}

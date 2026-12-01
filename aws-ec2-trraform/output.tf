
output "instance_id" {
  value = aws_instance.terraform_ec2.id
}

output "public_ip" {
  value = aws_instance.terraform_ec2.public_ip
}

output "private_ip" {
  value = aws_instance.terraform_ec2.private_ip
}

output "ami_id" {
  value = data.aws_ami.amazon_linux.id
}

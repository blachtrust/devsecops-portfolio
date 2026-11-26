# Training-only Terraform. Do NOT run terraform apply.
resource "aws_security_group" "admin_example" {
 name = "lesson8-admin"
 description = "Training only - do not deploy"
 vpc_id = "vpc-0123456789abcdef0"
 ingress {
 description = "SSH from approved training network"
 from_port = 22
 to_port = 22
 protocol = "tcp"
 cidr_blocks = ["10.10.10.0/24"]
 }
}


# aown-pipeline

Flask status app with a glassy UI, deployed via Docker on an AWS EC2 instance. Terraform provisions the infra once; GitHub Actions redeploys the app on each push.

## Workflow
- Terraform creates EC2 + security group and bootstraps Docker.
- GitHub Actions SSHs into EC2, pulls repo, builds image, runs container.
- Visit http://<EC2_PUBLIC_IP>:5000/ to see the glass UI.

## Infra (Terraform)
```bash
cd terraform
terraform init
terraform apply \
  -var "region=ap-south-1" \
  -var "key_name=<your-ec2-keypair-name>" \
  -var "ami_id=<ubuntu-22.04-ami-id>" \
  -var "github_repo_url=https://github.com/<youruser>/aown-pipeline.git"

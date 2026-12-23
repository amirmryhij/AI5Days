#!/bin/bash
echo "Provisioning cloud infrastructure via Terraform..."
terraform -chdir=terraform init
terraform -chdir=terraform apply -auto-approve

echo "Registering and deploying agent via Google Agents CLI..."
uvx google-agents-cli setup
agents-cli eval --dataset eval/golden_dataset.json
agents-cli deploy --runtime agent-engine

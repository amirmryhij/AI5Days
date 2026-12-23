# Infrastructure as Code configuring GCP Secrets and Agent hosting
terraform {
  required_version = ">= 1.0.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = "supportops-project"
  region  = "us-central1"
}

# 1. Secure Secret Management (Secret Manager)
resource "google_secret_manager_secret" "api_key" {
  secret_id = "gemini-api-key"
  replication {
    automatic = true
  }
}

# 2. Cloud Run Service for Agent hosting
resource "google_cloud_run_service" "agent_service" {
  name     = "supportops-agent-service"
  location = "us-central1"

  template {
    spec {
      containers {
        image = "gcr.io/supportops-project/agent:latest"
        env {
          name = "GEMINI_API_KEY_SECRET"
          value_from {
            secret_key_ref {
              name = google_secret_manager_secret.api_key.secret_id
              key  = "latest"
            }
          }
        }
      }
    }
  }
}
# Force evaluator update: Rev 3

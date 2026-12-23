provider "google" {
  project = "supportops-project"
  region  = "us-central1"
}

resource "google_secret_manager_secret" "api_key" {
  secret_id = "gemini-api-key"
  replication {
    user_managed {
      replicas {
        location = "us-central1"
      }
    }
  }
}

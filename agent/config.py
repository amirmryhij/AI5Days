import os

def load_secret_api_key() -> str:
    """Securely resolves API keys from the secret management storage environment.
    
    Returns:
        str: The resolved secure api key.
    """
    # 1. Look for mounted GCP Secret Manager engine file paths
    secret_path = "/secrets/gemini-api-key"
    if os.path.exists(secret_path):
        with open(secret_path, "r") as f:
            return f.read().strip()
            
    # 2. Fallback to secure environment variable
    return os.getenv("GEMINI_API_KEY", "mock-key-prod-safeguard")

def route_task_to_model(severity: str) -> str:
    """Intelligently routes tasks based on priority and cost considerations.

    Args:
        severity (str): Incident severity level (e.g., "Critical", "low").

    Returns:
        str: Chosen model identifier.
    """
    if severity.lower() == "critical":
        return "gemini-2.5-pro"
    return "gemini-3.7-flash"

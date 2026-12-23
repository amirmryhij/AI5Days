import re
from pydantic import BaseModel, Field

class IncidentStatusUpdate(BaseModel):
    incident_id: str = Field(..., description="The ticket ID following format INC-XXXXX")
    status: str = Field(..., description="The new status: 'Triaged' or 'Resolved'")

def query_synthetic_knowledge_base(query: str) -> str:
    """Queries our synthetic knowledge base for incident troubleshooting runbooks.

    Args:
        query (str): The search terms.

    Returns:
        str: Troubleshooting steps for the issue.
    """
    query = query.lower()
    if "memory" in query or "oom" in query:
        return "OOM (Out of Memory) detected. Runbook: 1. Identify leaking process. 2. Reboot service."
    return "Generic alert. Runbook: 1. Check application logs. 2. Escalate to L2 if persistent."

def update_incident_status(incident_id: str, status: str) -> str:
    """Updates the status of a synthetic incident ticket.

    Args:
        incident_id (str): The ticket ID (e.g., 'INC-12345').
        status (str): The new status ('Triaged' or 'Resolved').

    Returns:
        str: Structured confirmation message or guided error instructions.
    """
    if not re.match(r"^INC-\d+$", incident_id):
        return "ERROR: Failed to update incident. The incident_id must follow the format 'INC-<number>' (e.g., INC-12345). Please reformat and try again."
    
    if status not in ["Triaged", "Resolved"]:
        return "ERROR: Invalid status. The status parameter must be exactly 'Triaged' or 'Resolved'. Please correct the parameter."

    return f"CONFIRMED: Incident {incident_id} status successfully set to {status}."

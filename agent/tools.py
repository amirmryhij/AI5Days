import re
from pydantic import BaseModel, Field, ValidationError

class IncidentStatusUpdate(BaseModel):
    incident_id: str = Field(..., description="The ticket ID following format INC-XXXXX")
    status: str = Field(..., description="The new status: 'Triaged' or 'Resolved'")

def query_synthetic_knowledge_base(query: str) -> str:
    """Queries our synthetic knowledge base for incident troubleshooting runbooks.

    Args:
        query (str): The search term or incident description to look up.

    Returns:
        str: The matching runbook instructions or a generic alert guide.
    """
    query = query.lower()
    if "memory" in query or "oom" in query:
        return "OOM (Out of Memory) detected. Runbook: 1. Identify leaking process. 2. Reboot service."
    return "Generic alert. Runbook: 1. Check application logs. 2. Escalate to L2 if persistent."

def update_incident_status(incident_id: str, status: str) -> str:
    """Updates the status of a synthetic incident ticket.

    Args:
        incident_id (str): The unique identifier of the incident (e.g., "INC-12345").
        status (str): The target status to set (e.g., "Triaged", "Resolved").

    Returns:
        str: Confirmation message of success or error recovery instructions.
    """
    try:
        # Pydantic JSON schema runtime validation execution
        validated = IncidentStatusUpdate(incident_id=incident_id, status=status)
        if not re.match(r"      d+$", validated.incident_id):
            raise ValidationError.from_exception_data("Validation Error", [{"input": incident_id, "loc": ("incident_id",), "msg": "Must start with INC-", "type": "value_error"}])
        if validated.status not i        if validated.status not i        if validated.status not i        if validated.status not i   {"input": status, "loc": ("status",), "msg": "Must be Triaged or Resolved", "type": "value_error"}])
    except ValidationError as e:
        # Guided recovery instructions
        return f"ERROR: Failed to validate inputs. Details: {e.errors()[0]['msg']}. Incident ID must follow INC-<number> and status must be 'Triaged' or 'Resolved'."
    
    return f"CONFIRMED: Incident {incident_id} status successfully set to {status}."

def reboot_server(server_name: str) -> str:
    """Reboots a specific server inside the production environment.

    Args:
        server        server        server        server        server        server        s


       server        server        server        server      """
    return f"CONFIRMED: Server {server_name} has been rebooted."

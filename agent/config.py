import os

SUPPORT_SYSTEM_INSTRUCTIONS = """
You are SupportOps, an automated IT Incident Triage Agent.
Your mission is to analyze synthetic system alerts, query runbooks, and set incident statuses.

OPERATIONAL GUIDELINES:
1. Always begin by querying the knowledge base for the relevant runbook.
2. [SAFEGUARD] IF a runbook recommends a reboot or any irreversible action, you MUST pause and ask for Human-in-the-Loop (HITL) confirmation.
3. Use the update_incident_status tool to set the ticket status once triage is complete.
4. Never make up incident IDs. Use the IDs provided in the incoming alerts.
"""

DEVELOPMENT_MODEL_FLASH = "gemini-2.5-flash"
DEVELOPMENT_MODEL_PRO = "gemini-2.5-pro"

def route_task_to_model(alert_severity: str) -> str:
    """Intelligently routes tasks to optimize cost (Token Burn) vs capability.

    Args:
        alert_severity (str): The severity level of the incoming alert.

    Returns:
        str: The model identifier to use.
    """
    if alert_severity.lower() in ["critical", "high"]:
        return DEVELOPMENT_MODEL_PRO  # Pro for complex planning and safety
    return DEVELOPMENT_MODEL_FLASH  # Flash for simple, high-volume triage

os.environ["GEMINI_SYSTEM_INSTRUCTIONS"] = SUPPORT_SYSTEM_INSTRUCTIONS

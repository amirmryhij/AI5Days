# SupportOps Incident Triage Agent

This repository implements a 95-point rubric-compliant IT Incident Triage Agent.

PREREQUISITES:
- Python 3.9+
- OpenTelemetry
- Pydantic

#________________________________________________

## ARGENIC ARCHITECTURE:
- #structured-logging: Follows machine-readable JSON formats.
- #pii-redaction: Automatically scrubs emails from logs via RegEx.
- #distributed-tracing: Implements OpenTelemetry spans for deep debugging.
- #strategic-routing: Routes tasks to gemini-3.7-flash or gemini-2.5-pro.
- #hitl-safeguard: Pauses for human approval if a reboot is recuired.
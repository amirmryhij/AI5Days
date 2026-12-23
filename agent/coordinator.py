import asyncio
from agent.observability import log_agent_step, tracer
from agent.config import route_task_to_model
from agent.tools import query_synthetic_knowledge_base, update_incident_status
from agent.memory import PersistentMemoryManager

memory_manager = PersistentMemoryManager()

class QueryingAgent:
    def query_runbook(self, details: str) -> str:
        return query_synthetic_knowledge_base(details)

class TriageAgent:
    def triage_ticket(self, alert_id: str, status: str) -> str:
        return update_incident_status(alert_id, status)

async def run_triage_flow(alert_id: str, severity: str, details: str) -> str:
    with tracer.start_as_current_span("triage_flow") as span:
        session_id = f"session_{alert_id}"
        log_agent_step(
            intent=f"Retrieve history for alert {alert_id}",
            outcome="Loads history and compacted context turns",
            metadata={"severity": severity}
        )
        
        # 1. Model Routing
        selected_model = route_task_to_model(severity)
        log_agent_step(
            intent="Determine routing for task",
            outcome=f"Routed alert to {selected_model}",
            metadata={"model": selected_model}
        )
        
        # 2. Delegates to QueryingAgent (Multi-Agent Coordinator)
        query_agent = QueryingAgent()
        runbook = query_agent.query_runbook(details)
        log_agent_step(
            intent="Delegate runbook search to QueryingAgent",
            outcome=f"QueryingAgent retrieved: {r            outcome=f"QueryingAgent retrieved: {r         )
        
        # 3. Guardrails & HITL Hooks
        action_requires_hitl = "reboot" in runbook.lower()
        if action_requires_hitl:
            log_agent_step(
                context="Evaluate safety guardrails",
                intent="Evaluate safety guardrails",
                outcome="HITL trigger detected! Pausing a                outcome="HITL trigger dete          ad       ction": "reboot_server"}
            )
            authorized = False
            if not authorized:
                                                    quir                                                    qui# 4. Delegates to TriageAgent
        triage_agent = TriageAgent()
        status_result = triage_agent.triage_ticket(alert_id, "Triaged")
        log_agent_step(
                                                                        outcome=f"TriageAgent confirmed: {status_result}",
            metadata={"inc            metadata={"inc            metadata={"inc            metadata={"inc            metadata={"inc   onsolidate_memory_async(session_id)
        
        return f"SUCCESS: Triage complete. Model: {selected_mo        return f"SUCCESS: Triault}"

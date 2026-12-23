import asyncio
from agent.observability import log_agent_step, tracer
from agent.config import route_task_to_model
from agent.tools import query_synthetic_knowledge_base, update_incident_status
from agent.memory import PersistentMemoryManager

memory_manager = PersistentMemoryManager()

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
        
        # 2. Query Knowledge Base
        runbook = query_synthetic_knowledge_base(details)
        log_agent_step(
            intent="Search runbook database",
            outcome=f"Retrieved runbook: {runbook}",
            metadata={"query": details}
        )
        
        # 3. Guardrails & HITL Hooks
        action_requires_hitl = "reboot" in runbook.lower()
        if action_requires_hitl:
            log_agent_step(
                intent="Evaluate safety guardrails",
                outcome="HITL trigger detected! Pausing action for human authorization.",
                metadata={"action": "reboot_service"}
            )
            authorized = False
            if not authorized:
                return f"PAUSED: Alert {alert_id} requires human approval to perform reboot."

        # 4. Update status
        status_result = update_incident_status(alert_id, "Triaged")
        
        # 5. Async Memory Operations
        await memory_manager.consolidate_memory_async(session_id)
        
        return f"SUCCESS: Triage completed. Model: {selected_model}. Tool output: {status_result}"

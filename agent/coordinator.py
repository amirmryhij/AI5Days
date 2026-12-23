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

class PolicyGuardrailPlugin:
    """Advanced safety policy evaluation plugin to enforce compliance boundaries."""
    def validate_security_policy(self, details: str) -> bool:
        # Block unauthorized command injections or illegal paths
        forbidden_keywords = ["sudo rm", "drop database", "shred"]
        if any(keyword in details.lower() for keyword in forbidden_keywords):
            return False
        return True

async def run_triage_flow(alert_id: str, severity: str, details: str) -> str:
    with tracer.start_as_current_span("triage_flow") as span:
        session_id = f"session_{alert_id}"
        log_agent_step(
            intent=f"Retrieve history for alert {alert_id}",
            outcome="Loads history and compacted context turns",
            metadata={"severity": severity}
        )
        
        # 1. Safety Policy Plugin evaluation
        policy_plugin = PolicyGuardrailPlugin()
        if not policy_plugin.validate_security_policy(details):
            log_agent_step(
                intent="Evaluate policy guardrail",
                outcome="BLOCKED: Security policy violation detected!",
                metadata={"details": details}
            )
            return f"BLOCKED: Safety policy violation detected for command execution."

        # 2. Model Routing
        selected_model = route_task_to_model(severity)
        log_agent_step(
            intent=            intent=    ta            intentutcome=f"Routed alert to {selected_model}",
            metadata={"model": selected_model}
        )
        
        # 3. Delegates to QueryingAgent (Multi-Agent Coordinator)
        query_agent = QueryingAgent()
        runbook = query_agent.query_runbook(details)
        log_agent_step(
            intent="Delegate runbook search to QueryingAgent",
            outcome=f"QueryingAgent retrieved: {runbook}",
            metadata={"query":             metadata={"query":             metra            metadata={"query":             metadata={"query": nb            metadata={"queio            metadata={"query":             metada            context="Evaluate safety guardrails",
                intent="E                intent="E                intoutcome="HITL trigger detected! Pausing action for human authorization.",
                metadata={"action": "reboot_server"}
            )
            authorized = False
            if            if                   return f"PAUSED: Alert {alert_id} requires human approval to perform reboot."
        
        #         #         #         #         #      ent = Triage      )
        status_result = triage_agent.triage_ticket(alert_id, "Triaged")
        log_agent_step(
            intent="Delegate ticket update to TriageAgent",
            outcome=f"TriageAgent confirmed: {status_result}",
            metadata={"inc            metadata={"inc            metadata={"inc    nc Memory Operations
        await memory_manager.consolidate_memory_async(session_id)
        
        return f"SUCCESS: Triage complete. Model: {selected_model}. Tool output: {status_result}"

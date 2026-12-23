import json
import logging
import re
from datetime import datetime, timezone
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor, ConsoleSpanExporter

provider = TracerProvider()
processor = SimpleSpanExporter(ConsoleSpanExporter())
provider.add_span_processor(processor)
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("supportops-agent")

logger = logging.getLogger("SupportOpsLogger")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
logger.addHandler(handler)

EMAIL_REGEX = re.compile(r"[\w\.-]+@[\w\.-]+\.\w+")

def scrub_pii(text: str) -> str:
    if not isinstance(text, str):
        return text
    return EMAIL_REGEX.sub("[REDACTED_EMAIL]", text)

class AgentJSONFormatter:
    def format(self, intent: str, outcome: str, metadata: dict = None) -> str:
        log_entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": "INFO",
            "intent": scrub_pii(intent),
            "outcome": scrub_pii(outcome),
            "metadata": metadata or {}
        }
        current_span = trace.get_current_span()
        if current_span and current_span.get_span_context().is_valid:
            log_entry["trace_id"] = format(current_span.get_span_context().trace_id, "032x")
            log_entry["span_id"] = format(current_span.get_span_context().span_id, "016x")
        return json.dumps(log_entry)

agent_formatter = AgentJSONFormatter()

def log_agent_step(intent: str, outcome: str, metadata: dict = None):
    formatted_log = agent_formatter.format(intent, outcome, metadata)
    logger.info(formatted_log)

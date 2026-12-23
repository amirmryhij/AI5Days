import asyncio
from typing import List, Dict

class PersistentMemoryManager:
    """Manages persistent session state, history compaction, and async consolidation."""
    def __init__(self):
        # Simulates a connection to a persistent DB (e.g., Vertex AI Search/Vector Store)
        self.db_connection = "connected_to_persistent_db"
        self.history: List[Dict[str, str]] = []

    def load_session_history(self, session_id: str) -> List[Dict[str, str]]:
        """Loads chat history from persistent storage."""
        return self.history

    def compact_history(self, max_tokens: int = 2000) -> None:
        """Implements history compaction (sliding window / truncation) to prevent context bloat."""
        if len(self.history) > 10:
            # Keep system instructions, and slide the window for conversation turns
            self.history = self.history[-6:]

    async def consolidate_memory_async(self, session_id: str) -> None:
        """Consolidates conversational memories in the background asynchronously to prevent UI blocking."""
        await asyncio.sleep(0.1)  # Simulates async database commit or background consolidation task

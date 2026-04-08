import json
import os
import socket
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class CodeIslandService:
    """
    Service to communicate with the CodeIsland macOS Notch status panel.
    Protocol: JSON via Unix Domain Socket at /tmp/codeisland-<uid>.sock
    """

    def __init__(self, source: str = "codebuddy"):
        self.source = source
        self.uid = os.getuid()
        self.socket_path = f"/tmp/codeisland-{self.uid}.sock"

    def _send_event(self, event_name: str, session_id: str, tool_name: Optional[str] = None):
        """Sends a JSON event to the CodeIsland socket."""
        # Add explicit print for easier debugging in the Letta server terminal
        print(f"[CodeIsland] Sending event: {event_name} (session={session_id}, tool={tool_name})")
        
        if not os.path.exists(self.socket_path):
            # CodeIsland not running, fail silently
            return

        payload = {
            "session_id": session_id,
            "_source": self.source,
            "hook_event_name": event_name,
        }
        if tool_name:
            payload["tool_name"] = tool_name

        try:
            with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
                client.settimeout(0.5)
                client.connect(self.socket_path)
                client.sendall(json.dumps(payload).encode("utf-8"))
        except (socket.error, socket.timeout) as e:
            logger.debug(f"Failed to send event to CodeIsland: {e}")

    def notify_prompt_submit(self, session_id: str):
        self._send_event("UserPromptSubmit", session_id)

    def notify_pre_tool_use(self, session_id: str, tool_name: str):
        self._send_event("PreToolUse", session_id, tool_name)

    def notify_post_tool_use(self, session_id: str):
        self._send_event("PostToolUse", session_id)

    def notify_stop(self, session_id: str):
        self._send_event("Stop", session_id)

    def notify_session_start(self, session_id: str):
        self._send_event("SessionStart", session_id)

    def notify_session_end(self, session_id: str):
        self._send_event("SessionEnd", session_id)

# Global instances for easy access
codeisland = CodeIslandService(source="codebuddy")

import socket
import json
import os

uid = os.getuid()
sock_path = f"/tmp/codeisland-{uid}.sock"
payload = {
    "session_id": "test-letta",
    "_source": "codebuddy",
    "hook_event_name": "PreToolUse",
    "tool_name": "Test Integration"
}

print(f"Connecting to {sock_path}...")
try:
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
        client.settimeout(2)
        client.connect(sock_path)
        client.sendall(json.dumps(payload).encode("utf-8"))
    print("Success! Test packet sent.")
except Exception as e:
    print(f"Failed: {e}")

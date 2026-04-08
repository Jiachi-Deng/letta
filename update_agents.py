import sqlite3
import json
import os

db_path = os.path.expanduser("~/.letta/letta.db")

print(f"Connecting to {db_path}...")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Get all agents
cursor.execute("SELECT id, name, llm_config FROM agents WHERE is_deleted = 0")
agents = cursor.fetchall()

print(f"Found {len(agents)} active agents.")

for agent_id, name, llm_config_str in agents:
    print(f"Updating Agent: {name} ({agent_id})...")
    llm_config = json.loads(llm_config_str)
    
    # Update to MiniMax configuration
    llm_config["model"] = "MiniMax-M2.7"
    llm_config["model_endpoint_type"] = "minimax"
    llm_config["model_endpoint"] = "http://120.24.86.32:3000/anthropic"
    llm_config["provider_name"] = "minimax"
    llm_config["handle"] = "minimax/minimax-m2.7"
    
    # Update back to database
    cursor.execute(
        "UPDATE agents SET llm_config = ? WHERE id = ?",
        (json.dumps(llm_config), agent_id)
    )

conn.commit()
conn.close()
print("All agents updated successfully!")

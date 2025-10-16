import json
import os

MEMORY_FILE = "agents/agent_status.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

def update_agent(agent_name, data):
    memory = load_memory()
    memory[agent_name] = data
    save_memory(memory)

def get_agent_data(agent_name):
    memory = load_memory()
    return memory.get(agent_name, {})
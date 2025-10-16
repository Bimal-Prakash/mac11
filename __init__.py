# Fresh __init__.py for agents package
# Import all agent modules here for easy access

from .agent_dev import write_code
from .agent_ui import create_ui
from .agent_builder import build_executable
from .agent_doc import write_docs
from .agent_search import search_with_gemini, search_with_blackbox
from .agent_test import run_agent_tests
from .agent_api import integrate_apis
from .agent_memory import get_agent_data, update_agent, load_memory, save_memory
from .agent_comm import ask_for_help_if_needed

# Backward compatibility aliases
agent_dev = write_code
agent_ui = create_ui
agent_builder = build_executable
agent_doc = write_docs
agent_search = search_with_gemini
agent_test = run_agent_tests
agent_api = integrate_apis
agent_comm = ask_for_help_if_needed
agent_pm = None  # Will be handled by the orchestrator
agent_qa = None  # Will be handled by the orchestrator
agent_memory = None  # Will be handled by the orchestrator

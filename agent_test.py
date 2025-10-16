# agents/agent_test.py

import importlib

AGENTS_TO_TEST = {
    "Project Manager": ("agent_pm", "handle_project"),
    "UI Designer": ("agent_ui", "create_ui"),
    "Developer": ("agent_dev", "write_code"),
    "API Integrator": ("agent_api", "integrate_apis"),
    # "Search Agent": ("agent_search", "search_assistance"), # Removed search agent
    "QA Tester": ("agent_qa", "test_software"),
    "Builder": ("agent_builder", "build_executable"),
    "Documentation": ("agent_doc", "write_docs"),
    "Communicator": ("agent_comm", "ask_for_help_if_needed"),
    "Memory Agent": ("agent_memory", "remember_task"),
}

def execute_agent_test(agent_name, module_name, method_name, task_plan, ui_mock, code_mock, build_mock):
    """Executes the test for a single agent."""
    try:
        module = importlib.import_module(f"agents.{module_name}")
        method = getattr(module, method_name)

        # Provide relevant mock input based on agent role
        if method_name == "handle_project":
            result = method(task_plan["summary"])
        elif method_name == "create_ui":
            result = method(task_plan)
        elif method_name == "write_code":
            result = method(task_plan) # Removed ui_mock
        elif method_name == "integrate_apis":
            result = method(task_plan)
        elif method_name == "test_software":
            result = method(code_mock)
        elif method_name == "build_executable":
            result = method(code_mock)
        elif method_name == "write_docs":
            result = method(task_plan, build_mock)
        elif method_name == "ask_for_help_if_needed":
            result = method(task_plan)
        elif method_name == "remember_task":
            result = method(task_plan)
        else:
            result = "[No logic defined]"
        print(f"✅ {agent_name} ran successfully.\nOutput: {str(result)[:200]}\n")
    except Exception as e:
        print(f"❌ {agent_name} failed with error:\n{str(e)}\n")

def run_agent_tests(user_prompt="Create a weather app with API integration and dashboard"):
    print("🧪 Running AI Agent System Diagnostics...\n")
    
    # Initial input to be used by agents
    task_plan = {"summary": user_prompt, "requirements": [user_prompt]}
    ui_mock = {"ui": "Sample UI layout"}
    code_mock = "def mock_app(): pass"
    build_mock = "/outputs/builds/mock_app.exe"

    for agent_name, (module_name, method_name) in AGENTS_TO_TEST.items():
        try:
            module = importlib.import_module(f"agents.{module_name}")
            method = getattr(module, method_name)

            # Provide relevant mock input based on agent role
            if method_name == "handle_project":
                result = method(user_prompt)
            elif method_name == "create_ui":
                result = method(task_plan)
            elif method_name == "write_code":
                result = method(task_plan, ui_mock)
            elif method_name == "integrate_apis":
                result = method(task_plan)
            elif method_name == "search_assistance":
                result = method(task_plan)
            elif method_name == "test_software":
                result = method(code_mock)
            elif method_name == "build_executable":
                result = method(code_mock)
            elif method_name == "write_docs":
                result = method(task_plan, build_mock)
            elif method_name == "ask_for_help_if_needed":
                result = method(task_plan)
            elif method_name == "remember_task":
                result = method(task_plan)
            else:
                result = "[No logic defined]"

            print(f"✅ {agent_name} ran successfully.\nOutput: {str(result)[:200]}\n")

        except Exception as e:
            print(f"❌ {agent_name} failed with error:\n{str(e)}\n")

if __name__ == "__main__":
    user_prompt = input("🧪 Enter a sample software request for testing: ")
    run_agent_tests(user_prompt if user_prompt else "Build a simple blog website with admin panel")

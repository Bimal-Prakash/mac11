#!/usr/bin/env python3
"""
Dynamic Agent Orchestrator
Integrates all agents into a dynamic working model with workflow management
"""

import json
import time
import traceback
from typing import Dict, List, Any
from .agent_memory import get_agent_data, update_agent, load_memory, save_memory
from .agent_pm import agent_pm
from .agent_ui import create_ui
from .agent_dev import write_code
from .agent_builder import build_executable
from .agent_api import integrate_apis
from .agent_qa import run_tests
from .agent_doc import write_docs
from .agent_search import search_with_gemini
from .agent_comm import ask_for_help_if_needed

class DynamicAgentOrchestrator:
    """Orchestrates all agents in a dynamic workflow"""
    
    def __init__(self):
        self.config = self.load_config()
        self.workflows = self.config.get('workflows', {})
        self.agents = self.config.get('agents', {})
        
    def load_config(self) -> Dict[str, Any]:
        """Load agent configuration"""
        try:
            with open('configs/agent_config.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return self.create_default_config()
    
    def create_default_config(self) -> Dict[str, Any]:
        """Create default configuration if file doesn't exist"""
        return {
            "agents": {
                "PM Agent": {"priority": 1},
                "UI Agent": {"priority": 2},
                "Dev Agent": {"priority": 3},
                "Builder Agent": {"priority": 4},
                "Test Agent": {"priority": 5},
                "Doc Agent": {"priority": 6}
            },
            "workflows": {
                "default": {
                    "description": "Standard software development workflow",
                    "steps": ["PM Agent", "UI Agent", "Dev Agent", "Builder Agent", "Test Agent", "Doc Agent"]
                }
            }
        }
    
    def get_agent_status(self, agent_name: str) -> Dict[str, Any]:
        """Get current status of an agent"""
        return get_agent_data(agent_name)
    
    def check_dependencies(self, agent_name: str) -> bool:
        """Check if all dependencies for an agent are satisfied"""
        agent_config = self.agents.get(agent_name, {})
        dependencies = agent_config.get('dependencies', [])
        
        for dep in dependencies:
            dep_data = get_agent_data(dep)
            if not dep_data or 'status' in dep_data and dep_data['status'] != 'completed':
                return False
        return True
    
    def execute_agent(self, agent_name: str, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a specific agent with given task data"""
        print(f"\n🚀 Executing {agent_name}...")
        
        try:
            if agent_name == "PM Agent":
                pm = agent_pm(task_data.get('prompt', ''))
                result = pm.understand_request()
                update_agent(agent_name, {
                    "status": "completed",
                    "result": result,
                    "timestamp": time.time()
                })
                
            elif agent_name == "UI Agent":
                result = create_ui(task_data)
                update_agent(agent_name, {
                    "status": "completed",
                    "result": result,
                    "timestamp": time.time()
                })
                
            elif agent_name == "Dev Agent":
                result = write_code(task_data)
                update_agent(agent_name, {
                    "status": "completed",
                    "result": result,
                    "timestamp": time.time()
                })
                
            elif agent_name == "Builder Agent":
                result = build_executable(task_data)
                update_agent(agent_name, {
                    "status": "completed",
                    "result": result,
                    "timestamp": time.time()
                })
                
            elif agent_name == "API Agent":
                result = integrate_apis(task_data)
                update_agent(agent_name, {
                    "status": "completed",
                    "result": result,
                    "timestamp": time.time()
                })
                
            elif agent_name == "Test Agent":
                result = run_tests(task_data)
                update_agent(agent_name, {
                    "status": "completed",
                    "result": result,
                    "timestamp": time.time()
                })
                
            elif agent_name == "Doc Agent":
                result = write_docs(task_data, task_data.get('build_path', './outputs/build'))
                update_agent(agent_name, {
                    "status": "completed",
                    "result": result,
                    "timestamp": time.time()
                })
                
            elif agent_name == "Search Agent":
                query = task_data.get('prompt', '')
                result = search_with_gemini(query)
                update_agent(agent_name, {
                    "status": "completed",
                    "result": result,
                    "timestamp": time.time()
                })
                
            elif agent_name == "Communicator Agent":
                result = ask_for_help_if_needed(task_data)
                update_agent(agent_name, {
                    "status": "completed",
                    "result": result,
                    "timestamp": time.time()
                })
                
            else:
                raise ValueError(f"Unknown agent: {agent_name}")
                
            return {"success": True, "result": result}
            
        except Exception as e:
            update_agent(agent_name, {
                "status": "error",
                "error": str(e),
                "timestamp": time.time()
            })
            return {"success": False, "error": str(e)}
    
    def execute_workflow(self, workflow_name: str, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a complete workflow"""
        print(f"\n🎯 Starting workflow: {workflow_name}")
        
        workflow = self.workflows.get(workflow_name)
        if not workflow:
            return {"success": False, "error": f"Workflow '{workflow_name}' not found"}
        
        # Get agents sorted by priority
        sorted_agents = sorted(
            [(name, config) for name, config in self.agents.items()],
            key=lambda x: x[1].get('priority', 999)
        )
        
        results = {}
        
        for agent_name, agent_config in sorted_agents:
            if not self.check_dependencies(agent_name):
                print(f"⏳ Skipping {agent_name} - dependencies not met")
                continue
                
            print(f"\n📋 {agent_name} - Processing...")
            result = self.execute_agent(agent_name, task_data)
            results[agent_name] = result
            
            if not result['success']:
                print(f"❌ {agent_name} failed: {result.get('error')}")
                return {"success": False, "error": f"{agent_name} failed", "results": results}
                
            print(f"✅ {agent_name} completed successfully")
        
        return {"success": True, "results": results}
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get overall system status"""
        memory = load_memory()
        return {
            "total_agents": len(self.agents),
            "active_agents": len([a for a in memory.values() if a.get('status') == 'completed']),
            "system_status": "running",
            "last_update": max([a.get('timestamp', 0) for a in memory.values()], default=0),
            "agents": memory
        }
    
    def reset_system(self):
        """Reset all agent states"""
        save_memory({})
        print("🔄 System reset complete")
    
    def run_interactive_mode(self):
        """Run in interactive mode for testing"""
        print("\n🚀 MAC11 Dynamic Agent System")
        print("=" * 50)
        
        while True:
            print("\nAvailable workflows:")
            for name, workflow in self.workflows.items():
                print(f"  - {name}: {workflow.get('description', 'No description')}")
            
            choice = input("\nEnter workflow name (or 'quit' to exit): ").strip()
            
            if choice.lower() == 'quit':
                break
                
            if choice not in self.workflows:
                print("❌ Invalid workflow choice")
                continue
            
            prompt = input("Enter your prompt: ").strip()
            result = self.execute_workflow(choice, {"prompt": prompt})
            
            if result['success']:
                print("\n✅ Workflow completed successfully!")
                print("Results:", json.dumps(result['results'], indent=2))
            else:
                print(f"\n❌ Workflow failed: {result.get('error')}")

# Global orchestrator instance
orchestrator = DynamicAgentOrchestrator()

def run_workflow(workflow_name: str, task_data: Dict[str, Any]) -> Dict[str, Any]:
    """Convenience function to run a workflow"""
    return orchestrator.execute_workflow(workflow_name, task_data)

def get_status() -> Dict[str, Any]:
    """Get system status"""
    return orchestrator.get_system_status()

def reset_agents():
    """Reset all agents"""
    return orchestrator.reset_system()

if __name__ == "__main__":
    orchestrator.run_interactive_mode()

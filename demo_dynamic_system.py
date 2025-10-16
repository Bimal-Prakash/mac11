#!/usr/bin/env python3
"""
Demonstration of the Dynamic Agent System
Shows how all agents work together in a cohesive workflow
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.agent_orchestrator import orchestrator

def demo_complete_workflow():
    """Demonstrate the complete software development workflow"""
    
    print("🚀 MAC11 Dynamic Agent System Demo")
    print("=" * 50)
    
    # Example prompt for software development
    prompt = "Create a simple weather app with location search and current weather display"
    
    print(f"\n📋 User Prompt: {prompt}")
    
    # Execute complete workflow
    result = orchestrator.execute_workflow(
        "software_development",
        {"prompt": prompt}
    )
    
    if result['success']:
        print("\n✅ Complete workflow executed successfully!")
        print("\n📊 Results Summary:")
        
        for agent_name, agent_result in result['results'].items():
            if agent_result['success']:
                print(f"  ✅ {agent_name}: Completed")
            else:
                print(f"  ❌ {agent_name}: Failed - {agent_result.get('error', 'Unknown error')}")
                
        # Show final system status
        status = orchestrator.get_system_status()
        print(f"\n📈 System Status:")
        print(f"  Total Agents: {status['total_agents']}")
        print(f"  Active Agents: {status['active_agents']}")
        print(f"  System Status: {status['system_status']}")
        
    else:
        print(f"\n❌ Workflow failed: {result.get('error')}")

def demo_quick_prototype():
    """Demonstrate quick prototyping workflow"""
    
    print("\n🚀 Quick Prototype Demo")
    print("=" * 30)
    
    prompt = "Create a simple calculator app"
    
    result = orchestrator.execute_workflow(
        "quick_prototype",
        {"prompt": prompt}
    )
    
    if result['success']:
        print("\n✅ Quick prototype completed!")
        print("\n📊 Results:")
        for agent_name, agent_result in result['results'].items():
            print(f"  ✅ {agent_name}: {agent_result.get('result', 'Completed')}")

def demo_api_integration():
    """Demonstrate API integration workflow"""
    
    print("\n🚀 API Integration Demo")
    print("=" * 30)
    
    prompt = "Integrate weather API and location services"
    
    result = orchestrator.execute_workflow(
        "api_integration",
        {"prompt": prompt}
    )
    
    if result['success']:
        print("\n✅ API integration completed!")
        print("\n📊 Results:")
        for agent_name, agent_result in result['results'].items():
            print(f"  ✅ {agent_name}: {agent_result.get('result', 'Completed')}")

def show_system_overview():
    """Show system overview and capabilities"""
    
    print("\n📋 System Overview")
    print("=" * 30)
    
    status = orchestrator.get_system_status()
    
    print(f"System Name: MAC11 Dynamic Agent System")
    print(f"Total Agents: {status['total_agents']}")
    print(f"Available Workflows:")
    
    for name, workflow in orchestrator.workflows.items():
        print(f"  - {name}: {workflow.get('description', 'No description')}")
    
    print(f"\nAgent Details:")
    for agent_name, agent_config in orchestrator.agents.items():
        print(f"  - {agent_name}: {agent_config.get('description', 'No description')}")

if __name__ == "__main__":
    print("🎯 MAC11 Dynamic Agent System - Integration Demo")
    print("=" * 60)
    
    # Show system overview
    show_system_overview()
    
    # Run different demo scenarios
    demo_complete_workflow()
    demo_quick_prototype()
    demo_api_integration()
    
    print("\n🎉 Demo completed! The dynamic agent system is now integrated and ready for use.")
    print("\nTo use the system programmatically:")
    print("  from agents.agent_orchestrator import run_workflow")
    print("  result = run_workflow('software_development', {'prompt': 'your prompt'})")

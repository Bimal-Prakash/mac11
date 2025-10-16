#!/usr/bin/env python3
"""
MAC11 v1 – Main Orchestrator
Integrated multi-agent system for software development automation
"""

from agents.agent_orchestrator import orchestrator

def main():
    """Main entry point for the MAC11 system"""
    print("🚀 MAC11 v1 - Multi-Agent Software Development System")
    print("=" * 60)
    
    try:
        # Run the orchestrator in interactive mode
        orchestrator.run_interactive_mode()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Please check your configuration and try again.")

if __name__ == "__main__":
    main()

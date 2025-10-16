from .agent_memory import update_agent
import requests

# Mockup for Blackbox/Gemini integration
def search_with_blackbox(query):
    print("🔍 Search Agent: Searching via Blackbox...")
    response = f"Blackbox search result for: {query}"
    update_agent("Search Agent", {"blackbox_result": response})
    return response

def search_with_gemini(query):
    print("🔍 Search Agent: Searching via Gemini...")
    response = f"Gemini result for: {query}"
    update_agent("Search Agent", {"gemini_result": response})
    return response
from .agent_memory import get_agent_data, update_agent
from jinja2 import Environment, FileSystemLoader
import google.generativeai as genai
import os
import logging
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def write_code(task_plan):
    """Development agent function with Gemini integration"""
    print("💻 Dev Agent: Writing code...")
    
    try:
        # Get UI data for context
        ui_output = get_agent_data("UI Agent").get("ui", {})
        
        # Get API key from environment or config
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            # Try to read from api_keys.json
            try:
                with open('configs/api_keys.json', 'r') as f:
                    keys = json.load(f)
                    api_key = keys.get('gemini_api_key')
            except:
                pass
        
        if api_key:
            # Configure Gemini
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-pro')
            
            # Create prompt for code generation
            prompt = f"""
            Generate Python code for a software application based on:
            - Task plan: {task_plan}
            - UI components: {ui_output.get('components', [])}
            - Requirements: {task_plan.get('prompt', '')}
            
            Please provide complete, runnable Python code that implements the requested functionality.
            Include proper error handling, comments, and follow Python best practices.
            """
            
            # Generate code with Gemini
            response = model.generate_content(prompt)
            code_result = response.text
            
            # Clean up the code (remove markdown formatting if present)
            if code_result.startswith('```python'):
                code_result = code_result[9:]
            if code_result.startswith('```'):
                code_result = code_result[3:]
            if code_result.endswith('```'):
                code_result = code_result[:-3]
            code_result = code_result.strip()
            
        else:
            # Fallback to template-based generation
            logger.warning("No Gemini API key found, using template-based generation")
            env = Environment(loader=FileSystemLoader('.'))
            template = env.get_template('code_template.j2')
            code_result = template.render(
                components=ui_output.get('components', []),
                task_plan=task_plan
            )
        
        # Save the generated code
        output_dir = 'outputs'
        os.makedirs(output_dir, exist_ok=True)
        
        # Save to final_software.py
        with open(os.path.join(output_dir, 'final_software.py'), 'w') as f:
            f.write(code_result)
        
        # Update agent memory
        update_agent("Dev Agent", {
            "code": code_result,
            "status": "completed",
            "generated_with": "gemini" if api_key else "template"
        })
        
        return {"code": code_result, "success": True}
        
    except Exception as e:
        # Log the full error for debugging
        logger.exception(f"Error in Dev Agent: {e}")
        
        # Return empty code but don't fail the entire process
        update_agent("Dev Agent", {
            "code": "",
            "status": "error",
            "error": str(e)
        })
        return {"code": "", "success": False, "error": str(e)}

# Backward compatibility
agent_dev = write_code

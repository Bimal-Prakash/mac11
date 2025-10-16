# agents/agent_doc.py

def write_docs(task_plan, build_path):
    print("Doc Agent: Writing user guide and README...")
    doc_path = "./outputs/docs/README.txt"
    with open(doc_path, "w") as f:
        f.write(f"📘 Project Description: {task_plan}\\nOutput: {build_path}")

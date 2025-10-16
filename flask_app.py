# flask_app.py – Local Web Interface for MAC11
from flask import Flask, request, render_template_string
from agents import agent_pm, agent_dev, agent_qa, agent_ui, agent_builder, agent_doc, agent_search, agent_api, agent_comm

app = Flask(__name__)

HTML_PAGE = """
<!doctype html>
<title>🧠 MAC11 Software Builder</title>
<h2>Enter Your Software Requirement</h2>
<form method=post>
  <textarea name=prompt rows=5 cols=60 placeholder="e.g., I want a chatbot website that stores messages in Firebase"></textarea><br>
  <input type=submit value=Build>
</form>

{% if log %}
  <h3>🛠️ Build Log</h3>
  <pre>{{ log }}</pre>
  <h4>✅ Download:</h4>
  <a href="{{ build_path }}" download>📦 Click here to download your software</a>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def index():
    log = ""
    build_path = ""
    if request.method == "POST":
        prompt = request.form['prompt']

        log += "\n🤖 PM Agent working..."
        task_plan = agent_pm.handle_project(prompt)

        log += "\n🎨 UI Agent working..."
        ui_output = agent_ui.create_ui(task_plan)

        log += "\n💻 Dev Agent coding..."
        code_output = agent_dev.write_code(task_plan, ui_output)

        log += "\n🔌 API Agent integrating..."
        agent_api.integrate_apis(task_plan)

        log += "\n🔍 Search Agent fetching help..."
        agent_search.search_assistance(task_plan)

        log += "\n🧪 QA Agent testing..."
        agent_qa.test_software(code_output)

        log += "\n📦 Builder Agent compiling..."
        build_path = agent_builder.build_executable(code_output)

        log += "\n📝 Doc Agent documenting..."
        agent_doc.write_docs(task_plan, build_path)

        log += "\n📬 Communicator Agent checking..."
        agent_comm.ask_for_help_if_needed(task_plan)

        log += "\n\n✅ DONE! Software ready to download."

    return render_template_string(HTML_PAGE, log=log, build_path=build_path)

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for, flash
from task_manager import TaskManager

app = Flask(__name__)
app.secret_key = "super_secret_key"
manager = TaskManager()

@app.route("/")
def index():
    # Recarrega se o JSON foi alterado pela CLI
    manager.tasks = manager.storage.load_tasks()
    tasks = manager.list_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "")
    try:
        manager.add_task(title)
    except ValueError as e:
        flash(str(e))
    return redirect(url_for("index"))

@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    try:
        manager.complete_task(task_id)
    except ValueError as e:
        flash(str(e))
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    try:
        manager.remove_task(task_id)
    except ValueError as e:
        flash(str(e))
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True, port=5000)

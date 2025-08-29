from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)
tasks_file = "tasks.json"

# Load tasks from file
def load_tasks():
    try:
        with open(tasks_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# Save tasks to file
def save_tasks(tasks):
    with open(tasks_file, "w") as f:
        json.dump(tasks, f)

tasks = load_tasks()

@app.route("/", methods=["GET", "POST"])
def index():
    global tasks
    if request.method == "POST":
        if "add" in request.form:
            task = request.form.get("task")
            if task:
                tasks.append({"task": task, "completed": False})
                save_tasks(tasks)
        elif "complete" in request.form:
            index = int(request.form.get("complete"))
            tasks[index]["completed"] = not tasks[index]["completed"]
            save_tasks(tasks)
        elif "delete" in request.form:
            index = int(request.form.get("delete"))
            tasks.pop(index)
            save_tasks(tasks)
        return redirect("/")
    return render_template("index.html", tasks=tasks)

if __name__ == "__main__":
    app.run(debug=True)

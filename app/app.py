from flask import Flask, render_template, request, redirect
from models import db, Task
import os

app = Flask(__name__)

# DB config from env
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URL")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.before_first_request
def create_tables():
    db.create_all()

@app.route("/")
def index():
    tasks = Task.query.all()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    task_name = request.form.get("task")
    new_task = Task(task=task_name, status="Pending")
    db.session.add(new_task)
    db.session.commit()
    return redirect("/")

@app.route("/complete/<int:id>")
def complete_task(id):
    task = Task.query.get(id)
    task.status = "Completed"
    db.session.commit()
    return redirect("/")

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run()

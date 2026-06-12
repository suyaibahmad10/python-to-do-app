from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory database to store tasks. Each task is a dictionary.
todos = [
    {"id": 1, "task": "Learn Flask fundamentals", "done": False},
    {"id": 2, "task": "Build a To-Do App", "done": True}
]

@app.route('/')
def index():
    # Renders the homepage and passes the existing tasks
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add():
    # Gets the task text from the HTML form submission
    task_text = request.form.get('todo_item')
    if task_text:
        # Generates a basic incremental ID
        new_id = len(todos) + 1 if todos else 1
        todos.append({"id": new_id, "task": task_text, "done": False})
    return redirect(url_for('index'))

@app.route('/delete/<int:todo_id>')
def delete(todo_id):
    # Filters out the target item from the list
    global todos
    todos = [t for t in todos if t['id'] != todo_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    # host='0.0.0.0' allows external access from your Mac
    app.run(host='0.0.0.0', port=5000, debug=True)

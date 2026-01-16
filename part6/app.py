from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory task data
TASKS = [
    {'id': 1, 'title': 'Learn Flask', 'status': 'Completed', 'priority': 'High', 'due_date': '2024-01-20'},
    {'id': 2, 'title': 'Build To-Do App', 'status': 'In Progress', 'priority': 'Medium', 'due_date': '2024-01-25'},
    {'id': 3, 'title': 'Push to GitHub', 'status': 'Pending', 'priority': 'Low', 'due_date': '2024-02-01'}
]

# Home - display all tasks
@app.route('/')
def index():
    stats = get_stats()
    return render_template('index.html', tasks=TASKS, stats=stats)

# Add new task
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        new_task = {
            'id': len(TASKS) + 1,
            'title': request.form['title'],
            'status': request.form['status'],
            'priority': request.form['priority'],
            'due_date': request.form['due_date']
        }
        TASKS.append(new_task)
        return redirect(url_for('index'))
    return render_template('add.html')

# Single task details
@app.route('/task/<int:task_id>')
def task(task_id):
    task_item = next((t for t in TASKS if t['id'] == task_id), None)
    if task_item is None:
        return redirect(url_for('index'))
    return render_template('task.html', task=task_item)

# Delete task
@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    global TASKS
    TASKS = [t for t in TASKS if t['id'] != task_id]
    return redirect(url_for('index'))

# About page
@app.route('/about')
def about():
    return render_template('about.html')

# Filter tasks by priority
@app.route('/priority/<name>')
def priority_filter(name):
    name = name.capitalize()
    if name not in ['High', 'Medium', 'Low']:
        return redirect(url_for('index'))
    
    filtered_tasks = [t for t in TASKS if t['priority'] == name]
    stats = get_stats(filtered_tasks)
    return render_template('priority.html', tasks=filtered_tasks, priority=name, stats=stats)

# Calculate statistics
def get_stats(task_list=None):
    if task_list is None:
        task_list = TASKS
    
    total = len(task_list)
    completed = len([t for t in task_list if t['status'] == 'Completed'])
    pending = len([t for t in task_list if t['status'] == 'Pending'])
    in_progress = len([t for t in task_list if t['status'] == 'In Progress'])
    
    return {
        'total': total,
        'completed': completed,
        'pending': pending,
        'in_progress': in_progress,
        'completion_rate': round((completed / total * 100) if total > 0 else 0, 1)
    }

@app.route('/test')
def test():
    return "Flask is working!"


if __name__ == '__main__':
    app.run(debug=True)

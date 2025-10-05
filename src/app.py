# src/app.py

from flask import Flask, render_template, request, redirect, url_for
from database.connection import db
from bson.objectid import ObjectId

app = Flask(__name__)

# ----------------- Home Route with optional filter -----------------
@app.route('/')
def home():
    status_filter = request.args.get('status')  # "pending" / "completed" / None
    if status_filter in ['pending', 'completed']:
        tasks = list(db.tasks.find({'status': status_filter}))
    else:
        tasks = list(db.tasks.find())
    return render_template('index.html', tasks=tasks, current_filter=status_filter)

# ----------------- Add Task Route -----------------
@app.route('/add-task', methods=['POST'])
def add_task():
    title = request.form.get('title')
    description = request.form.get('description')
    status = request.form.get('status', 'pending')

    if title:
        db.tasks.insert_one({
            'title': title,
            'description': description,
            'status': status
        })
    return redirect(url_for('home'))

# ----------------- Delete Task Route -----------------
@app.route('/delete-task/<task_id>')
def delete_task(task_id):
    db.tasks.delete_one({'_id': ObjectId(task_id)})
    return redirect(url_for('home'))

# ----------------- Test DB Route -----------------
@app.route('/test-db')
def test_db():
    tasks = list(db.tasks.find())
    return {'tasks': tasks}

# ----------------- Run Flask App -----------------
if __name__ == '__main__':
    # host='0.0.0.0' -> allows access from mobile / same network devices
    app.run(debug=True, host='0.0.0.0', port=5000)

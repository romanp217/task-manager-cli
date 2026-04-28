import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r') as f:
        return json.load(f)

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

def add_task(description):
    tasks = load_tasks()
    task_id = max([t['id'] for t in tasks], default=0) + 1
    tasks.append({
        'id': task_id,
        'description': description,
        'done': False,
        'created_at': datetime.now().isoformat()
    })
    save_tasks(tasks)
    print(f"Task added (ID: {task_id})")

def list_tasks(show_all=False):
    tasks = load_tasks()
    if not tasks:
        print("No tasks.")
        return
    for task in tasks:
        if show_all or not task['done']:
            status = "✓" if task['done'] else "✗"
            print(f"{task['id']}. [{status}] {task['description']}")

def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t['id'] != task_id]
    save_tasks(tasks)
    print(f"Task {task_id} deleted.")

def mark_done(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = True
            save_tasks(tasks)
            print(f"Task {task_id} marked as done.")
            return
    print(f"Task {task_id} not found.")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python task_manager.py [add|list|done|delete] [arguments]")
        sys.exit(1)

    command = sys.argv[1]
    if command == "add":
        if len(sys.argv) < 3:
            print("Please provide a description.")
        else:
            add_task(" ".join(sys.argv[2:]))
    elif command == "list":
        show_all = "--all" in sys.argv
        list_tasks(show_all)
    elif command == "done":
        if len(sys.argv) < 3:
            print("Please provide task ID.")
        else:
            mark_done(int(sys.argv[2]))
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Please provide task ID.")
        else:
            delete_task(int(sys.argv[2]))
    else:
        print("Unknown command.")

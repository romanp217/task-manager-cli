# Task Manager CLI

A simple command-line task manager written in Python. Tasks are stored in a JSON file.

## Features

- Add a task
- List tasks (pending or all)
- Mark a task as done
- Delete a task

## Installation

```bash
git clone https://github.com/romanp217/task-manager-cli.git
cd task-manager-cli
python3 -m venv venv
source venv/bin/activate
```

## Usage

```bash
# Add a task
python task_manager.py add "Buy groceries"

# List pending tasks
python task_manager.py list

# List all tasks (including done)
python task_manager.py list --all

# Mark task as done (by ID)
python task_manager.py done 1

# Delete task
python task_manager.py delete 1
```

## Data Storage

Tasks are saved in `tasks.json` in the same directory.

## License

MIT

# Task Manager CLI

[![CI](https://github.com/romanp217/task-manager-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/romanp217/task-manager-cli/actions/workflows/ci.yml)

A small command-line task manager written in Python, using only the standard library.
Tasks are stored in a JSON file.

## Usage

```bash
python task_manager.py add "Buy groceries"   # add a task
python task_manager.py list                  # pending tasks
python task_manager.py list --all            # include completed tasks
python task_manager.py done 1                # mark task 1 as done
python task_manager.py delete 1              # delete task 1
python task_manager.py --help                # all options
```

```
$ python task_manager.py list --all
  1. [x] Buy groceries
  2. [ ] Prepare interview notes
```

Tasks are saved to `tasks.json` in the current folder. Use `--file path/to/tasks.json`
or the `TASKS_FILE` environment variable to store them elsewhere.

## Design

- `TaskStore` handles loading and saving, so the storage logic is separate from the command-line interface
- `argparse` subcommands give built-in help and input validation
- Unknown task IDs exit with a non-zero status code, so the tool works well in scripts

## Tests

```bash
pip install pytest
pytest
```

## License

[MIT](LICENSE)

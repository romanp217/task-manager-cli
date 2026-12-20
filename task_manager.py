"""A small command-line task manager that stores tasks in a JSON file."""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

DEFAULT_TASKS_FILE = Path(os.environ.get("TASKS_FILE", "tasks.json"))


class TaskStore:
    """Loads and saves tasks from a JSON file."""

    def __init__(self, path: Path = DEFAULT_TASKS_FILE):
        self.path = Path(path)

    def load(self) -> list[dict]:
        if not self.path.exists():
            return []
        with self.path.open(encoding="utf-8") as f:
            return json.load(f)

    def save(self, tasks: list[dict]) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2, ensure_ascii=False)

    def add(self, description: str) -> dict:
        tasks = self.load()
        task = {
            "id": max((t["id"] for t in tasks), default=0) + 1,
            "description": description,
            "done": False,
            "created_at": datetime.now().isoformat(timespec="seconds"),
        }
        tasks.append(task)
        self.save(tasks)
        return task

    def list(self, include_done: bool = False) -> list[dict]:
        return [t for t in self.load() if include_done or not t["done"]]

    def mark_done(self, task_id: int) -> bool:
        tasks = self.load()
        for task in tasks:
            if task["id"] == task_id:
                task["done"] = True
                self.save(tasks)
                return True
        return False

    def delete(self, task_id: int) -> bool:
        tasks = self.load()
        remaining = [t for t in tasks if t["id"] != task_id]
        if len(remaining) == len(tasks):
            return False
        self.save(remaining)
        return True


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Manage your tasks from the command line.")
    parser.add_argument("--file", type=Path, default=DEFAULT_TASKS_FILE, help="path to the tasks JSON file")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add a new task")
    add.add_argument("description", nargs="+", help="task description")

    lst = sub.add_parser("list", help="list tasks")
    lst.add_argument("--all", action="store_true", help="include completed tasks")

    done = sub.add_parser("done", help="mark a task as done")
    done.add_argument("id", type=int)

    delete = sub.add_parser("delete", help="delete a task")
    delete.add_argument("id", type=int)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    store = TaskStore(args.file)

    if args.command == "add":
        task = store.add(" ".join(args.description))
        print(f"Added task {task['id']}: {task['description']}")
    elif args.command == "list":
        tasks = store.list(include_done=args.all)
        if not tasks:
            print("No tasks.")
        for task in tasks:
            mark = "x" if task["done"] else " "
            print(f"{task['id']:>3}. [{mark}] {task['description']}")
    elif args.command == "done":
        if not store.mark_done(args.id):
            print(f"Task {args.id} not found.", file=sys.stderr)
            return 1
        print(f"Task {args.id} marked as done.")
    elif args.command == "delete":
        if not store.delete(args.id):
            print(f"Task {args.id} not found.", file=sys.stderr)
            return 1
        print(f"Task {args.id} deleted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

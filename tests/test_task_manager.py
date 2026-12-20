import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from task_manager import TaskStore, main  # noqa: E402


def test_add_and_list(tmp_path):
    store = TaskStore(tmp_path / "tasks.json")
    store.add("Write tests")
    store.add("Ship it")
    assert [t["description"] for t in store.list()] == ["Write tests", "Ship it"]


def test_done_tasks_hidden_by_default(tmp_path):
    store = TaskStore(tmp_path / "tasks.json")
    task = store.add("Write tests")
    assert store.mark_done(task["id"])
    assert store.list() == []
    assert len(store.list(include_done=True)) == 1


def test_delete_and_missing_ids(tmp_path):
    store = TaskStore(tmp_path / "tasks.json")
    task = store.add("Temporary")
    assert store.delete(task["id"])
    assert not store.delete(task["id"])
    assert not store.mark_done(999)


def test_cli_round_trip(tmp_path, capsys):
    path = str(tmp_path / "tasks.json")
    assert main(["--file", path, "add", "Buy", "groceries"]) == 0
    assert main(["--file", path, "done", "1"]) == 0
    assert main(["--file", path, "list", "--all"]) == 0
    assert "[x] Buy groceries" in capsys.readouterr().out
    assert main(["--file", path, "delete", "42"]) == 1

import pytest

from todo.store import TodoStore


def test_add_and_list():
    store = TodoStore()
    store.add("buy milk")
    store.add("run tests")
    assert store.list() == [("buy milk", False), ("run tests", False)]


def test_complete_marks_done():
    store = TodoStore()
    store.add("ship feature")
    store.complete(0)
    assert store.list() == [("ship feature", True)]


def test_complete_invalid_index_raises():
    store = TodoStore()
    with pytest.raises(IndexError):
        store.complete(0)


def test_add_empty_raises():
    store = TodoStore()
    with pytest.raises(ValueError):
        store.add("   ")


def test_clear():
    store = TodoStore()
    store.add("a")
    store.clear()
    assert store.list() == []


def test_cli_run_list_empty(capsys):
    from todo.cli import run
    from todo.store import TodoStore

    assert run(TodoStore(), ["list"]) == 0
    assert "(empty)" in capsys.readouterr().out
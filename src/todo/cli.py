"""Command-line interface for the teaching todo demo."""

from __future__ import annotations

import argparse
import sys

from todo.store import TodoStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="todo",
        description="Tiny todo list for learning pytest and GitHub Actions.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="Show all todos")

    add_p = sub.add_parser("add", help="Add a todo")
    add_p.add_argument("text", nargs="+", help="Todo description")

    done_p = sub.add_parser("done", help="Mark a todo complete (0-based index)")
    done_p.add_argument("index", type=int)

    sub.add_parser("clear", help="Remove all todos")

    return parser


def run(store: TodoStore, argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "list":
        items = store.list()
        if not items:
            print("(empty)")
            return 0
        for i, (text, done) in enumerate(items):
            mark = "x" if done else " "
            print(f"[{mark}] {i}: {text}")
        return 0

    if args.command == "add":
        store.add(" ".join(args.text))
        return 0

    if args.command == "done":
        try:
            store.complete(args.index)
        except IndexError as exc:
            print(exc, file=sys.stderr)
            return 1
        return 0

    if args.command == "clear":
        store.clear()
        return 0

    parser.error(f"unknown command {args.command!r}")
    return 2


def main(argv: list[str] | None = None) -> None:
    raise SystemExit(run(TodoStore(), argv))


if __name__ == "__main__":
    main()
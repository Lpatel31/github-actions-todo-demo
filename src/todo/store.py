"""In-memory todo list used by the CLI and tests."""


class TodoStore:
    def __init__(self) -> None:
        self._items: list[tuple[str, bool]] = []

    def add(self, text: str) -> None:
        if not text.strip():
            raise ValueError("Todo text cannot be empty")
        self._items.append((text.strip(), False))

    def list(self) -> list[tuple[str, bool]]:
        return list(self._items)

    def complete(self, index: int) -> None:
        if index < 0 or index >= len(self._items):
            raise IndexError(f"No todo at index {index}")
        text, _ = self._items[index]
        self._items[index] = (text, True)

    def clear(self) -> None:
        self._items.clear()
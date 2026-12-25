"""Examples of four design patterns for a teaching project."""

from collections.abc import Callable
from typing import Protocol


class Settings:
    """Singleton for immutable process-wide defaults (not thread-safe)."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @property
    def language(self):
        """An immutable setting prevents hidden shared-state mutations."""
        return "ru"


class Exporter(Protocol):
    """An interchangeable export contract."""

    def export(self, text: str) -> str:
        """Transform the supplied report."""


class TextExporter:
    """Plain text export."""

    def export(self, text: str) -> str:
        return text


class HtmlExporter:
    """Escape untrusted text when producing HTML."""

    def export(self, text: str) -> str:
        import html
        return f"<p>{html.escape(text)}</p>"


def create_exporter(kind: str) -> Exporter:
    """Simple Factory: centralize choosing a concrete exporter."""
    factories = {"text": TextExporter, "html": HtmlExporter}
    try:
        return factories[kind]()
    except KeyError as error:
        raise ValueError("Неизвестный формат") from error


class TaskEvents:
    """Observer with deterministic callback order and unsubscription."""

    def __init__(self):
        self._listeners: list[Callable[[str], None]] = []

    def subscribe(self, callback: Callable[[str], None]) -> None:
        if callback not in self._listeners:
            self._listeners.append(callback)

    def unsubscribe(self, callback: Callable[[str], None]) -> None:
        self._listeners.remove(callback)

    def notify(self, message: str) -> None:
        for callback in tuple(self._listeners):
            callback(message)


class Report:
    """Strategy: the client can replace its export algorithm at runtime."""

    def __init__(self, strategy: Exporter):
        self.strategy = strategy

    def render(self, text: str) -> str:
        return self.strategy.export(text)


def main():
    """Show identity, factory selection, notifications and strategy swap."""
    print("Один экземпляр:", Settings() is Settings())
    events = TaskEvents()
    events.subscribe(print)
    events.notify("Задача создана")
    report = Report(create_exporter("text"))
    print(report.render("Отчёт"))
    report.strategy = create_exporter("html")
    print(report.render("Отчёт <готов>"))


if __name__ == "__main__":
    main()

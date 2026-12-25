from typing import Protocol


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


class Report:
    """Strategy: the client can replace its export algorithm at runtime."""

    def __init__(self, strategy: Exporter):
        self.strategy = strategy

    def render(self, text: str) -> str:
        return self.strategy.export(text)


if __name__ == "__main__":
    report = Report(TextExporter())
    print(report.render("Отчёт <готов>"))
    report.strategy = HtmlExporter()
    print(report.render("Отчёт <готов>"))

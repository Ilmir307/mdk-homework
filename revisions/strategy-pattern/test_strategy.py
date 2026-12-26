"""Контракт Strategy, переключение и экранирование пользовательского текста."""

from strategy import HtmlExporter, Report, TextExporter


def test_runtime_switch():
    report = Report(TextExporter())
    assert report.render("<готов>") == "<готов>"
    report.strategy = HtmlExporter()
    assert report.render("<готов>") == "<p>&lt;готов&gt;</p>"


def test_empty_and_escaping():
    assert TextExporter().export("") == ""
    assert HtmlExporter().export("") == "<p></p>"
    assert HtmlExporter().export("A & B") == "<p>A &amp; B</p>"

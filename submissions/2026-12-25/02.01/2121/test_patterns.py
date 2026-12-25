"""Behavior checks, including failure cases and subscriptions."""

import pytest

from patterns import Report, Settings, TaskEvents, create_exporter


def test_singleton():
    assert Settings() is Settings()


def test_factory():
    assert create_exporter("text").export("x") == "x"
    assert create_exporter("html").export("<x>") == "<p>&lt;x&gt;</p>"
    with pytest.raises(ValueError):
        create_exporter("exe")


def test_observer():
    messages = []
    events = TaskEvents()
    events.subscribe(messages.append)
    events.subscribe(messages.append)
    events.notify("created")
    assert messages == ["created"]
    events.unsubscribe(messages.append)
    events.notify("deleted")
    assert messages == ["created"]


def test_strategy():
    report = Report(create_exporter("text"))
    assert report.render("x") == "x"
    report.strategy = create_exporter("html")
    assert report.render("x") == "<p>x</p>"

"""Use the integer-floor contract implied by the task's fixed example."""


def example_function(value: int) -> int:
    """Double values > 10, otherwise return the floored integer half."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError("Expected an integer")
    if value > 10:
        return value * 2
    return value // 2

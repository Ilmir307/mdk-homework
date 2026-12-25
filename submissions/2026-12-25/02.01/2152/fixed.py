"""A minimal refactoring of the exact snippet supplied in the LMS."""


def calculate_sum(a, b):
    """Return a + b, preserving the original operands' addition semantics.

    No numeric conversion is introduced: strings and lists retain their
    existing concatenation behavior. Unsupported types raise TypeError.
    """
    return a + b

"""Unit tests for the lab server."""

from application import TestMe as ServerValues


def test_take_five():
    assert ServerValues.take_five() == 5


def test_port():
    assert ServerValues.port() == 8000

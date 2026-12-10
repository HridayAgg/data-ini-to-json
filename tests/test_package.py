"""Tests for the package's public surface."""

import data_ini_to_json
from data_ini_to_json import greet


def test_greet_empty_name():
    # Boundary: an empty name is still formatted, not treated as the default.
    assert greet("") == "hello, "


def test_public_exports_exist():
    for name in data_ini_to_json.__all__:
        assert hasattr(data_ini_to_json, name)

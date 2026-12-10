"""Behavioural tests for the command-line entry point."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

from data_ini_to_json import __version__
from data_ini_to_json.cli import build_parser, main


def test_build_parser_defaults_to_world():
    assert build_parser().parse_args([]).name == "world"


def test_build_parser_accepts_positional_name():
    assert build_parser().parse_args(["factory"]).name == "factory"


def test_main_greets_default_name(capsys):
    assert main([]) == 0
    assert capsys.readouterr().out == "hello, world\n"


def test_main_greets_given_name(capsys):
    assert main(["ci"]) == 0
    assert capsys.readouterr().out == "hello, ci\n"


def test_version_flag_prints_version_and_exits_zero(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--version"])
    assert excinfo.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_unknown_flag_exits_with_usage_error(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--bogus"])
    assert excinfo.value.code == 2
    captured = capsys.readouterr()
    assert "--bogus" in captured.err
    assert "usage:" in captured.err


def test_running_as_module_uses_main_guard():
    src = Path(__file__).resolve().parents[1] / "src"
    env = {**os.environ, "PYTHONPATH": str(src)}
    result = subprocess.run(
        [sys.executable, "-m", "data_ini_to_json.cli"],
        capture_output=True,
        text=True,
        env=env,
    )
    assert result.returncode == 0
    assert result.stdout == "hello, world\n"

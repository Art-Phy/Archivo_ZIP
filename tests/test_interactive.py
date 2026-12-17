
from unittest.mock import patch

from archivo_zip.interactive import (
    ask_yes_no,
    show_compression_summary,
    show_main_menu,
    confirm_compression,
    ask_compression_profile,
)


def test_ask_yes_no_returns_true() -> None:
    with patch("builtins.input", return_value="y"):
        assert ask_yes_no("Continue?") is True


def test_ask_yes_no_returns_false() -> None:
    with patch("builtins.input", return_value="n"):
        assert ask_yes_no("Continue?") is False


def test_ask_yes_no_retries_invalid_answer() -> None:
    with patch("builtins.input", side_effect=["potato", "y"]):
        assert ask_yes_no("Continue?") is True


def test_show_compression_summary(capsys) -> None:
    show_compression_summary(
        source="my_project",
        output="backup.zip",
        recursive=True,
        default_excludes=True,
    )

    captured = capsys.readouterr()

    assert "Compression Summary" in captured.out
    assert "Source: my_project" in captured.out
    assert "Output: backup.zip" in captured.out
    assert "Recursive: Yes" in captured.out
    assert "Default exclusions: Yes" in captured.out


def test_confirm_compression_accepts_yes() -> None:
    with patch("builtins.input", return_value="y"):
        assert confirm_compression() is True


def test_confirm_compression_accepts_no() -> None:
    with patch("builtins.input", return_value="n"):
        assert confirm_compression() is False


import pytest


@pytest.mark.parametrize(
    ("option", "expected"),
    [
        ("1", "general"),
        ("2", "python"),
        ("3", "node"),
    ],
)
def test_ask_compression_profile_valid_options(monkeypatch, option, expected):
    monkeypatch.setattr("builtins.input", lambda _: option)

    assert ask_compression_profile() == expected


def test_ask_compression_profile_defaults_to_general(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "")

    assert ask_compression_profile() == "general"


def test_ask_compression_profile_retries_invalid_option(monkeypatch):
    answers = iter(["potato", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    assert ask_compression_profile() == "python"


def test_compression_summary_displays_profile(capsys):
    show_compression_summary(
        source="project",
        output="project.zip",
        recursive=True,
        default_excludes=True,
        profile="python",
    )

    output = capsys.readouterr().out

    assert "Profile: Python" in output


def test_compression_summary_defaults_to_general(capsys):
    show_compression_summary(
        source="project",
        output="project.zip",
        recursive=True,
        default_excludes=True,
    )

    output = capsys.readouterr().out

    assert "Profile: General" in output

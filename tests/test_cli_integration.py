
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

from archivo_zip.cli import run_cli_mode, run_interactive_mode



def test_cli_help_command() -> None:
    result = subprocess.run(
        ["archivo-zip", "--help"],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert "Compress one or more files into a ZIP archive" in result.stdout



def test_cli_compress_file(tmp_path: Path) -> None:
    source_file = tmp_path / "document.txt"
    source_file.write_text("Hello ZIP", encoding="utf-8")

    output_zip = tmp_path / "backup.zip"

    result = subprocess.run(
        [
            "archivo-zip",
            str(source_file),
            "-o",
            str(output_zip),
        ],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert output_zip.exists()



def test_cli_python_profile_excludes_venv(tmp_path):
    project = tmp_path / "project"
    project.mkdir()

    source = project / "main.py"
    source.write_text("print('Hello!')")

    venv = project / ".venv"
    venv.mkdir()

    dependency = venv / "dependency.py"
    dependency.write_text("print('Dependency')")

    output_zip = tmp_path / "backup.zip"

    run_cli_mode(
        [str(project)],
        str(output_zip),
        recursive=True,
        profile="python",
    )

    with ZipFile(output_zip) as archive:
        assert "project/main.py" in archive.namelist()
        assert "project/.venv/dependency.py" not in archive.namelist()



def test_interactive_python_profile_excludes_venv(tmp_path, monkeypatch):
    project = tmp_path / "project"
    project.mkdir()

    source = project / "main.py"
    source.write_text("print('Hello, Python!')")

    venv = project / ".venv"
    venv.mkdir()

    dependency = venv / "dependency.py"
    dependency.write_text("print('Dependency')")

    output_zip = tmp_path / "project.zip"

    answers = iter([
        "2",             # One folder
        str(project),    # Folder path
        "y",             # Include subfolders
        "y",             # Use recommended exclusions
        "2",             # Python profile
        "",              # Default ZIP output
        "y",             # Confirm compression
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    assert run_interactive_mode() is True
    assert output_zip.exists()

    with ZipFile(output_zip) as archive:
        assert "project/main.py" in archive.namelist()
        assert "project/.venv/dependency.py" not in archive.namelist()

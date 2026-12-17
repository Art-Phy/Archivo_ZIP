
from pathlib import Path
from zipfile import ZipFile

from archivo_zip.zipper import collect_files, compress_files, get_archive_name, should_exclude, build_exclude_patterns



def test_compress_single_file(tmp_path: Path) -> None:
    source_file = tmp_path / "example.txt"
    source_file.write_text("Hello ZIP!", encoding="utf-8")

    output_zip = tmp_path / "result.zip"

    result = compress_files([source_file], output_zip)

    assert result.files == [source_file]
    assert result.stats.files_count == 1
    assert result.stats.original_size == source_file.stat().st_size
    assert result.stats.compressed_size == output_zip.stat().st_size
    assert result.stats.elapsed_time >= 0
    assert output_zip.exists()

    with ZipFile(output_zip, "r") as zip_file:
        assert zip_file.namelist() == ["example.txt"]
        assert zip_file.read("example.txt").decode("utf-8") == "Hello ZIP!"



def test_compress_multiple_files(tmp_path: Path) -> None:
    file_one = tmp_path / "one.txt"
    file_two = tmp_path / "two.txt"

    file_one.write_text("One", encoding="utf-8")
    file_two.write_text("Two", encoding="utf-8")

    output_zip = tmp_path / "files.zip"

    result = compress_files([file_one, file_two], output_zip)

    assert result.files == [file_one, file_two]

    with ZipFile(output_zip, "r") as zip_file:
        assert sorted(zip_file.namelist()) == ["one.txt", "two.txt"]



def test_ignore_missing_files(tmp_path: Path) -> None:
    existing_file = tmp_path / "existing.txt"
    missing_file = tmp_path / "missing.txt"

    existing_file.write_text("Existing", encoding="utf-8")

    output_zip = tmp_path / "result.zip"

    result  = compress_files([existing_file, missing_file], output_zip)

    assert result.files == [existing_file]

    with ZipFile(output_zip, "r") as zip_file:
        assert zip_file.namelist() == ["existing.txt"]



def test_create_output_directory_if_missing(tmp_path: Path) -> None:
    source_file = tmp_path / "example.txt"
    source_file.write_text("Hello", encoding="utf-8")

    output_zip = tmp_path / "nested" / "folder" / "result.zip"

    result = compress_files([source_file], output_zip)

    assert result.files == [source_file]
    assert output_zip.exists()



def test_collect_files_recursive(tmp_path: Path) -> None:
    folder = tmp_path / "docs"
    folder.mkdir()

    file_one = folder / "one.txt"
    file_two = folder / "two.txt"

    file_one.write_text("One", encoding="utf-8")
    file_two.write_text("Two", encoding="utf-8")

    collected = collect_files([folder], recursive=True)

    assert sorted(file.name for file in collected) == ["one.txt", "two.txt"]



def test_collect_files_non_recursive_ignores_directory(tmp_path: Path) -> None:
    folder = tmp_path / "docs"
    folder.mkdir()

    collected = collect_files([folder], recursive=False)

    assert collected == []



def test_get_archive_name_recursive(tmp_path: Path) -> None:
    root = tmp_path / "project"
    nested = root / "docs"

    nested.mkdir(parents=True)

    file_path = nested / "report.txt"
    file_path.write_text("test", encoding="utf-8")

    archive_name = get_archive_name(file_path, [root], recursive=True)

    assert archive_name == "project/docs/report.txt"



def test_compress_recursive_directory_preserves_structure(tmp_path: Path) -> None:
    root = tmp_path / "project"
    docs = root / "docs"
    invoices = root / "invoices"

    docs.mkdir(parents=True)
    invoices.mkdir(parents=True)

    file_one = docs / "report.txt"
    file_two = invoices / "report.txt"

    file_one.write_text("docs", encoding="utf-8")
    file_two.write_text("invoices", encoding="utf-8")

    output_zip = tmp_path / "backup.zip"

    compress_files([root], output_zip, recursive=True)

    with ZipFile(output_zip, "r") as zip_file:
        contents = sorted(zip_file.namelist())

    assert contents == [
        "project/docs/report.txt",
        "project/invoices/report.txt",
    ]


def test_should_exclude_file_inside_excluded_directory():
    file_path = Path("project/.venv/lib/python3.14/site-packages/example.py")

    assert should_exclude(file_path, [".venv"]) is True


def test_should_not_exclude_file_outside_excluded_directory():
    file_path = Path("project/src/example.py")

    assert should_exclude(file_path, [".venv"]) is False



def test_build_exclude_patterns_with_python_profile():
    patterns = build_exclude_patterns(profile="python")

    assert ".venv" in patterns
    assert ".git" in patterns
    assert len(patterns) == len(set(patterns))



def test_build_exclude_patterns_without_defaults():
    patterns = build_exclude_patterns(
        use_defaults=False,
        profile="node",
    )

    assert "node_modules" in patterns
    assert ".git" not in patterns



def test_build_exclude_patterns_with_custom_patterns():
    patterns = build_exclude_patterns(
        exclude_patterns=["*.log"],
        profile="python",
    )

    assert ".venv" in patterns
    assert "*.log" in patterns



def test_compress_files_with_python_profile(tmp_path):
    project = tmp_path / "project"
    project.mkdir()

    source = project / "main.py"
    source.write_text("print('Hello, Python!')")

    venv = project / ".venv"
    venv.mkdir()

    dependency = venv / "dependency.py"
    dependency.write_text("print('Dependency')")

    output_zip = tmp_path / "archive.zip"

    result = compress_files(
        [project],
        output_zip,
        recursive=True,
        profile="python",
    )

    assert source in result.files
    assert dependency not in result.files

    with ZipFile(output_zip) as archive:
        assert "project/main.py" in archive.namelist()
        assert "project/.venv/dependency.py" not in archive.namelist()



def test_python_profile_without_default_excludes(tmp_path):
    project = tmp_path / "project"
    project.mkdir()

    source = project / "main.py"
    source.write_text("print('Hello!')")

    git_dir = project / ".git"
    git_dir.mkdir()
    git_file = git_dir / "config"
    git_file.write_text("[core]")

    venv = project / ".venv"
    venv.mkdir()
    dependency = venv / "dependency.py"
    dependency.write_text("print('Dependency')")

    output_zip = tmp_path / "archive.zip"

    result = compress_files(
        [project],
        output_zip,
        recursive=True,
        profile="python",
        use_default_excludes=False,
    )

    assert source in result.files
    assert git_file in result.files
    assert dependency not in result.files

    with ZipFile(output_zip) as archive:
        names = archive.namelist()

        assert "project/main.py" in names
        assert "project/.git/config" in names
        assert "project/.venv/dependency.py" not in names



def test_compress_files_does_not_create_zip_for_missing_files(tmp_path):
    source = tmp_path / "missing.txt"
    output_zip = tmp_path / "archive.zip"

    result = compress_files([source], output_zip)

    assert result.files == []
    assert result.stats.files_count == 0
    assert result.stats.original_size == 0
    assert result.stats.compressed_size == 0
    assert not output_zip.exists()



def test_compress_files_does_not_create_zip_for_empty_directory(tmp_path):
    source = tmp_path / "empty"
    source.mkdir()

    output_zip = tmp_path / "archive.zip"

    result = compress_files(
        [source],
        output_zip,
        recursive=True,
    )

    assert result.files == []
    assert not output_zip.exists()



def test_compress_files_does_not_create_zip_when_all_files_are_excluded(tmp_path):
    source = tmp_path / "example.pyc"
    source.write_bytes(b"example")

    output_zip = tmp_path / "archive.zip"

    result = compress_files([source], output_zip)

    assert result.files == []
    assert not output_zip.exists()



def test_compress_files_preserves_existing_zip_when_no_files_are_valid(tmp_path):
    output_zip = tmp_path / "archive.zip"

    with ZipFile(output_zip, "w") as archive:
        archive.writestr("original.txt", "Original content")

    original_content = output_zip.read_bytes()

    result = compress_files(
        [tmp_path / "missing.txt"],
        output_zip,
    )

    assert result.files == []
    assert output_zip.read_bytes() == original_content



def test_compress_zero_byte_file(tmp_path):
    source = tmp_path / "__init__.py"
    source.touch()

    output_zip = tmp_path / "archive.zip"

    result = compress_files([source], output_zip)

    assert output_zip.exists()
    assert result.files == [source]
    assert result.stats.files_count == 1
    assert result.stats.original_size == 0
    assert result.stats.compressed_size > 0

    with ZipFile(output_zip) as archive:
        assert "__init__.py" in archive.namelist()
        assert archive.read("__init__.py") == b""

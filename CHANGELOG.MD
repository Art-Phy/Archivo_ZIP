
## CHANGELOG

Todos los cambios relevantes de este proyecto serán documentados aquí.

---

### [1.9.0] - 19.12.2026

#### Added
- Predefined compression profiles: General, Python and Node.js.
- New `profiles.py` module for compression profile management.
- New `--profile` CLI argument for selecting compression profiles.
- Interactive compression profile selection when compressing directories.
- Python profile for excluding virtual environments, caches and generated files.
- Node.js profile for excluding dependencies, build artifacts and generated directories.
- Support for combining compression profiles with default and custom exclusion patterns.
- Compression profile information in the interactive confirmation summary.
- Automated tests for profile validation, CLI integration and interactive profile selection.
- Regression tests for directory exclusions, empty compression operations and zero-byte files.

#### Changed
- Centralized exclusion pattern management.
- Automatic removal of duplicate exclusion patterns.
- Improved directory exclusion handling.
- Improved compression result reporting.
- Default exclusions can be disabled independently of compression profile exclusions.
- Compression statistics are now displayed only when at least one valid file has been compressed.
- Expanded automated test suite from 33 to 68 tests.

#### Fixed
- Files inside excluded directories are now correctly excluded from compression.
- Existing directories are no longer incorrectly reported as missing files.
- Empty ZIP archives are no longer created when no valid files are available for compression.
- Existing ZIP archives are no longer overwritten when no valid files are available for compression.
- Compression statistics no longer display misleading percentages when the original size is zero.
- Valid zero-byte files remain supported and can be compressed successfully.

---

### [1.8.0] - 31.08.2026

#### Added
- Compression statistics after each operation.
- `CompressionStats` model for storing compression metrics.
- `CompressionResult` model for returning compressed files and statistics together.
- Original file size calculation.
- Final ZIP size calculation.
- Compression elapsed time measurement using `perf_counter()`.
- Compression ratio calculation.
- Size increase detection when the resulting ZIP is larger than the original content.
- Human-readable size formatting using B, KB, MB, GB and TB.
- Automated tests for compression statistics and CLI statistics output.

#### Changed
- `compress_files()` now returns a structured `CompressionResult`.
- CLI and interactive modes now display compression statistics after successful operations.
- Improved compression result reporting.
- Project license changed from MIT to All Rights Reserved.

---

### [1.7.0] - 10.07.2026

#### Added
- Automatic output ZIP filename generation in interactive mode.
- Compression confirmation before execution.
- Automatic default ZIP naming based on the selected file or directory.

#### Changed
- Improved interactive workflow.
- Reduced required user input.
- Enhanced user experience with smarter defaults.

---

### [1.6.0] - 16.06.2026

#### Added
- Friendly interactive mode with guided menus.
- Interactive selection for:
  - Single file compression.
  - Directory compression.
  - Multiple file compression.
- Interactive configuration of recursive compression.
- Interactive configuration of default exclusions.
- Compression summary before execution.
- Interactive session loop for multiple compressions.
- Dedicated `interactive.py` module.
- Automated tests for interactive functionality.

#### Changed
- Improved user experience for non-technical users.
- Refactored architecture to separate interactive UI from CLI logic.

---

### [1.5.0] - 31.05.2026

#### Added
- Recursive directory compression.
- Directory structure preservation inside ZIP archives.
- Custom exclusion patterns via `--exclude`.
- Default exclusion patterns.
- `--no-default-excludes` option.
- Compression progress bar using `tqdm`.

#### Changed
- Improved archive creation workflow.
- Improved backup-oriented usage.

---

### [1.4.0] - 24.05.2026

#### Added
- Installable CLI command via `pyproject.toml`.
- Editable installation support using `pip install -e .`.
- Shell command execution via `archivo-zip`.
- CLI integration tests using subprocess.

#### Changed
- Project packaging updated to standard Python package format.
- Improved usability by removing dependency on manual `PYTHONPATH`.

---

### [1.3.0] - 12.05.2026

#### Added
- CLI arguments mode using `argparse`.
- Support for compressing files directly via command-line arguments.
- CLI parser tests.
- `--help` command support.

#### Changed
- CLI architecture updated to support dual execution modes:
  - Interactive mode
  - Arguments mode

---

### [1.2.0] - 09.05.2026

#### Added
- Modular project structure using `src/` layout.
- Package execution support via `python -m archivo_zip`.
- Automated tests with `pytest`.
- Automatic ZIP output path normalization.
- Automatic `.zip` extension handling.
- Automatic output directory creation.

#### Changed
- Compression logic separated from CLI interaction.
- Refactored project architecture for maintainability.
- Improved path validation and user experience.

---

### [1.1.0] - 26.10.2025

#### Added
- Interactive compression loop.
- Drag & drop file support via terminal.
- Error handling for invalid files.
- Option to repeat compression without restarting.
- Initial `requirements.txt`.

#### Changed
- Unified previous scripts into `zip_manager.py`.

---

### [1.0.0] - 14.10-2024

Initial release.
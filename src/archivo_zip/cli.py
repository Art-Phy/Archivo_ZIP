
"""CLI for ZIP file compression."""

import argparse
import os
import shlex
from pathlib import Path

from archivo_zip.profiles import COMPRESSION_PROFILES
from archivo_zip.zipper import compress_files
from archivo_zip.stats import CompressionStats, format_size
from archivo_zip.interactive import (
    ask_default_excludes,
    ask_multiple_files,
    ask_output_zip,
    ask_recursive_option,
    ask_single_path,
    ask_yes_no,
    confirm_compression,
    show_compression_summary,
    show_main_menu,
    ask_compression_profile,
)



def parse_input_paths(user_input: str) -> list[Path]:
    """Parse dragged file paths from terminal input."""
    return [Path(path).expanduser().resolve() for path in shlex.split(user_input)]



def normalize_output_zip(output_path: str) -> Path:
    """Normalize output ZIP path."""
    output_zip = Path(output_path).expanduser()

    if not output_zip.is_absolute():
        output_zip = Path.cwd() / output_zip

    output_zip = output_zip.resolve()

    if output_zip.is_dir():
        output_zip = output_zip / "archive.zip"

    if output_zip.suffix.lower() != ".zip":
        output_zip = output_zip.with_suffix(".zip")

    return output_zip



def ask_user_data() -> tuple[list[Path], Path]:
    """Ask the user for input files and output ZIP path."""
    print("=== ZIP FILE COMPRESSOR ===\n")
    print("Drag one or more files into this window and press Enter:\n")

    input_text = input("Files: ").strip()
    input_paths = parse_input_paths(input_text)

    print("\nEnter the output ZIP path")
    print("Example: /Users/youruser/Desktop/result.zip\n")

    output_text = input("ZIP file: ").strip()
    output_zip = normalize_output_zip(output_text)

    return input_paths, output_zip



def print_results(input_paths: list[Path], compressed_files: list[Path], output_zip: Path) -> None:
    """Display compression results."""
    for file_path in compressed_files:
        print(f"✅ Added: {file_path}")

    missing_files = [path for path in input_paths if not path.exists()]

    for file_path in missing_files:
        print(f"File not found: {file_path}")

    if compressed_files:
        print("\nCompression completed successfully.")
        print(f"📦 ZIP file created at: {output_zip}\n")
    else:
        print("\n⚠️ No valid files were compressed.\n")



def run_interactive_mode() -> bool:
    """Run interactive mode."""
    option = show_main_menu()

    if option == "4":
        return False
    
    recursive = False
    use_default_excludes = True
    profile = "general"

    if option == "1":
        input_paths = [ask_single_path("File path")]

    elif option == "2":
        input_paths = [ask_single_path("Folder path")]
        recursive = ask_recursive_option()
        use_default_excludes = ask_default_excludes()
        profile = ask_compression_profile()

    elif option == "3":
        input_paths = ask_multiple_files()

    output_zip = normalize_output_zip(
        str(
            ask_output_zip(input_paths)
        )
    )

    show_compression_summary(
        source=", ".join(str(path) for path in input_paths),
        output=str(output_zip),
        recursive=recursive,
        default_excludes=use_default_excludes,
        profile=profile,
    )

    if not confirm_compression():
        print("\nCompression cancelled.\n")
        return True

    result = compress_files(
        input_paths,
        output_zip,
        recursive=recursive,
        use_default_excludes=use_default_excludes,
        profile=profile,
    )

    print_results(input_paths, result.files, output_zip)
    print_statistics(result.stats)
    return True



def run_cli_mode(
    files: list[str],
    output: str,
    recursive: bool = False,
    exclude_patterns: list[str] | None = None,
    use_default_excludes: bool = True,
    profile: str | None = None,
) -> None:
    """Run CLI argument mode."""
    input_paths = [Path(file).expanduser().resolve() for file in files]
    output_zip = normalize_output_zip(output)

    result = compress_files(
        input_paths,
        output_zip,
        recursive=recursive,
        exclude_patterns=exclude_patterns,
        use_default_excludes=use_default_excludes,
        profile=profile,
    )

    print_results(
        input_paths,
        result.files,
        output_zip,
    )

    print_statistics(result.stats)



def build_parser() -> argparse.ArgumentParser:
    """Build CLI argument parser."""
    parser = argparse.ArgumentParser(
        description="Compress one or more files into a ZIP archive."
    )

    parser.add_argument(
        "files",
        nargs="*",
        help="Files to compress.",
    )

    parser.add_argument(
        "-o",
        "--output",
        help="Output ZIP file path.",
    )

    parser.add_argument(
        "-r",
        "--recursive",
        action="store_true",
        help="Compress files inside directories recursively.",
    )

    parser.add_argument(
        "--exclude",
        nargs="*",
        default=[],
        help="Exclude files matching patterns."
    )

    parser.add_argument(
        "--no-default-excludes",
        action="store_true",
        help="Disable built-in exclusion patterns."
    )

    parser.add_argument(
        "--profile",
        choices=sorted(COMPRESSION_PROFILES),
        default=None,
        help="Compression profile with predefined exclusion patterns"
    )

    return parser



def print_statistics(stats: CompressionStats) -> None:
    """Display compression statistics."""

    if stats.files_count == 0:
        return

    print("\nCompression statistics:")
    print(f"Files:          {stats.files_count}")
    print(f"Original size:  {format_size(stats.original_size)}")
    print(f"ZIP size:       {format_size(stats.compressed_size)}")

    if stats.original_size == 0:
        print("Size increase:  N/A (original size is zero)")
    elif stats.compressed_size <= stats.original_size:
        print(f"Space saved:    {stats.compression_ratio:.1f}%")
    else:
        print(f"Size increase:  {stats.size_change_percentage:.1f}%")

    print(f"Time:           {stats.elapsed_time:.2f} s")



def main() -> None:
    """Application entry point."""
    parser = build_parser()
    args = parser.parse_args()

    if args.files and args.output:
        run_cli_mode(
            args.files, 
            args.output, 
            recursive=args.recursive, 
            exclude_patterns=args.exclude, 
            use_default_excludes=not args.no_default_excludes,
            profile=args.profile,
        )
    else:
        while True:
            continue_program = run_interactive_mode()

            if not continue_program:
                print("\nExiting the program. See you!\n")
                break

            if not ask_yes_no("Compress something else?"):
                print("\nExiting the program. See you!\n")
                break



if __name__ == "__main__":
    main()

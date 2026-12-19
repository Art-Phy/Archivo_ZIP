
"""Core ZIP compression logic"""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
from tqdm import tqdm
from fnmatch import fnmatch
from time import perf_counter

from archivo_zip.profiles import get_profile_patterns
from archivo_zip.stats import CompressionResult, CompressionStats


DEFAULT_EXCLUDE_PATTERNS = [
    ".DS_Store",
    "*.pyc",
    "__pycache__",
    ".git",
    ".pytest_cache",
]



def build_exclude_patterns(
    exclude_patterns: list[str] | None = None, 
    use_defaults: bool = True,
     profile: str | None = None,
) -> list[str]:
    """Build exclusion patterns from default, profile and custom patterns"""
    patterns: list[str] = []

    if use_defaults:
        patterns.extend(DEFAULT_EXCLUDE_PATTERNS)

    if profile is not None:
        patterns.extend(get_profile_patterns(profile))

    if exclude_patterns:
        patterns.extend(exclude_patterns)

    return list(dict.fromkeys(patterns))



def should_exclude(file_path: Path, patterns: list[str] | None = None) -> bool:
    """Check whether a file or any parent directory should be excluded"""
    if not patterns:
        return False
    
    for pattern in patterns:
        if fnmatch(file_path.name, pattern):
            return True
        
        if fnmatch(str(file_path), pattern):
            return True

        if any(fnmatch(parent.name, pattern) for parent in file_path.parents):
            return True
        
    return False



def collect_files(input_paths: list[Path], recursive: bool = False, exclude_patterns: list[str] | None = None) -> list[Path]:
    """
    Collect valid files from input paths.

    Args:
        input_paths: List of file or directory paths.
        recursive: Whether to collect files recursively from directories.

    Returns:
        List of files ready to be compressed.
    """
    collected_files: list[Path] = []

    for path in input_paths:
        if path.is_file():
            if not should_exclude(path, exclude_patterns):
                collected_files.append(path)
            continue

        if path.is_dir() and recursive:
            for file in path.rglob("*"):
                if not file.is_file():
                    continue
                if should_exclude(file, exclude_patterns):
                    continue

                collected_files.append(file)

    return collected_files



def get_archive_name(file_path: Path, input_paths: list[Path], recursive: bool=False) -> str:
    """
    Get the internal archive name for a file.

    Args:
        file_path: File path to include in the ZIP archive.
        input_paths: Original input paths provided by the user.
        recursive: Wether recursive directory compression is enabled.
    
    Returns:
        Internal ZIP archive path.
    """
    if not recursive:
        return file_path.name
    
    for input_path in input_paths:
        if input_path.is_dir():
            try:
                return str(file_path.relative_to(input_path.parent))
            except ValueError:
                continue

    return file_path.name



def compress_files(
    input_paths: list[Path], 
    output_zip: Path, 
    recursive: bool = False, 
    exclude_patterns: list[str] | None = None, 
    use_default_excludes: bool = True,
    profile: str | None = None,
) -> CompressionResult:
    """
    Compress valid files into a ZIP archive.

    Args:
        input_paths: List of file or directory paths to compress.
        output_zip: Destination ZIP file path.
        recursive: Wether to include files inside directories recursively.

    Returns:
        List of files successfully added to the ZIP.
    """
    compressed_files: list[Path] = []
    
    patterns = build_exclude_patterns(exclude_patterns, use_defaults=use_default_excludes, profile=profile)
    files_to_compress = collect_files(input_paths, recursive=recursive, exclude_patterns=patterns)
    if not files_to_compress:
        return CompressionResult(
            files=[],
            stats=CompressionStats(
                files_count=0,
                original_size=0,
                compressed_size=0,
                elapsed_time=0.0,
            ),
        )
    original_size = sum(file_path.stat().st_size for file_path in files_to_compress)

    output_zip.parent.mkdir(parents=True, exist_ok=True)

    start_time = perf_counter()

    with ZipFile(output_zip, "w", compression=ZIP_DEFLATED) as zip_file:
        for file_path in tqdm(
            files_to_compress, desc="Compressing", unit="file",
        ):  
            zip_file.write(file_path, arcname=get_archive_name(file_path, input_paths, recursive=recursive),)
            compressed_files.append(file_path)

    elapsed_time = perf_counter() - start_time
    compressed_size = output_zip.stat().st_size

    stats = CompressionStats(
        files_count=len(compressed_files),
        original_size=original_size,
        compressed_size=compressed_size,
        elapsed_time=elapsed_time,
    )

    return CompressionResult(
        files=compressed_files,
        stats=stats,
    )

"""Predefined compression exclusion profiles"""


COMPRESSION_PROFILES: dict[str, list[str]] = {
    "general": [],
    "python": [
        ".venv",
        "venv",
        "__pycache__",
        "*.pyc",
        ".pytest_cache",
        ".mpy_cache",
        "*.egg-info",
        "build",
        "dist",
    ],
    "node": [
        "node_modules",
        "dist",
        "build",
        "coverage",
        ".next",
    ],
}



def get_profile_patterns(profile: str) -> list[str]:
    """Return exclusion patterns for a compression profile"""
    try:
        return COMPRESSION_PROFILES[profile].copy()
    except KeyError:
        raise ValueError(f"Unknown compression profile: {profile}") from None

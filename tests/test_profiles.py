"""Tests for predefined compression profiles."""

import pytest

from archivo_zip.profiles import COMPRESSION_PROFILES, get_profile_patterns


@pytest.mark.parametrize(
    "profile",
    ["general", "python", "node"],
)
def test_get_profile_patterns(profile):
    assert get_profile_patterns(profile) == COMPRESSION_PROFILES[profile]



def test_general_profile_has_no_additional_patterns():
    assert get_profile_patterns("general") == []



def test_unknown_profile_raises_value_error():
    with pytest.raises(ValueError, match="Unknown compression profile"):
        get_profile_patterns("potato")



def test_profile_patterns_returns_copy():
    patterns = get_profile_patterns("python")
    patterns.append("custom_pattern")

    assert "custom_pattern" not in COMPRESSION_PROFILES["python"]

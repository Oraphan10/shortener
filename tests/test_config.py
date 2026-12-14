"""unit test ของการอ่าน config จาก env var"""

import pytest

from app.config import load_settings


def test_base_url_trailing_slash_is_removed(monkeypatch):
    monkeypatch.setenv("BASE_URL", "https://sho.rt/")
    assert load_settings().base_url == "https://sho.rt"


def test_invalid_log_level_raises(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "verbose")
    with pytest.raises(ValueError, match="LOG_LEVEL"):
        load_settings()

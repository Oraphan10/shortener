"""integration test ของชั้น repository กับ SQLite จริง (ไฟล์ชั่วคราวจาก tmp_path)"""

import sqlite3

import pytest

from app.repository import Link


def make_link(code="abc123", url="https://example.com"):
    return Link(code=code, url=url, clicks=0, created_at="2026-09-28T00:00:00+00:00")


# ตัวอย่างที่เขียนให้แล้ว: fixture repo ได้ไฟล์ฐานข้อมูลเปล่าใหม่ทุก test
def test_add_then_get_returns_same_link(repo):
    repo.add(make_link())
    assert repo.get("abc123") == make_link()


def test_get_unknown_code_returns_none(repo):
    assert repo.get("nope00") is None


def test_increment_clicks(repo):
    repo.add(make_link())
    repo.increment_clicks("abc123")
    repo.increment_clicks("abc123")
    assert repo.get("abc123").clicks == 2


def test_ping_fails_when_database_is_broken(repo, tmp_path):
    repo.path = str(tmp_path)  # ชี้ไปที่โฟลเดอร์ ไม่ใช่ไฟล์ฐานข้อมูล
    with pytest.raises(sqlite3.Error):
        repo.ping()

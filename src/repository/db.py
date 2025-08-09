from __future__ import annotations
import sqlite3
from typing import List, Tuple

from src.config import settings


SCHEMA = """
CREATE TABLE IF NOT EXISTS analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT,
    result TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS comparisons (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_a TEXT,
    file_b TEXT,
    result TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""


def ensure_db(path: str | None = None):
    db_path = path or settings.DATABASE_PATH
    conn = sqlite3.connect(db_path)
    try:
        conn.executescript(SCHEMA)
        conn.commit()
    finally:
        conn.close()


def save_analysis(filename: str, result: str):
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    try:
        conn.execute("INSERT INTO analyses(filename, result) VALUES (?, ?)", (filename, result))
        conn.commit()
    finally:
        conn.close()


def list_analyses(limit: int = 50) -> List[Tuple[int, str, str, str]]:
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    try:
        cur = conn.execute(
            "SELECT id, filename, result, created_at FROM analyses ORDER BY id DESC LIMIT ?",
            (limit,),
        )
        return list(cur.fetchall())
    finally:
        conn.close()


def save_comparison(file_a: str, file_b: str, result: str):
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    try:
        conn.execute("INSERT INTO comparisons(file_a, file_b, result) VALUES (?, ?, ?)", (file_a, file_b, result))
        conn.commit()
    finally:
        conn.close()


def list_comparisons(limit: int = 50) -> List[Tuple[int, str, str, str, str]]:
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    try:
        cur = conn.execute(
            "SELECT id, file_a, file_b, result, created_at FROM comparisons ORDER BY id DESC LIMIT ?",
            (limit,),
        )
        return list(cur.fetchall())
    finally:
        conn.close()

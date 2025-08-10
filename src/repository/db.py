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

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT,
    role TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS company_profiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    ruc TEXT UNIQUE,
    social_reason TEXT,
    legal_situation TEXT,
    constitution_date TEXT,
    company_type TEXT,
    country TEXT,
    city TEXT,
    region TEXT,
    province TEXT,
    canton TEXT,
    main_economic_activity TEXT,
    suscripted_capital REAL,
    supercias_compliant INTEGER,
    sri_compliant INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS licitations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    entity TEXT,
    modality TEXT,
    code TEXT,
    status TEXT,
    object TEXT,
    reference_budget REAL,
    country TEXT,
    province TEXT,
    city TEXT,
    canton TEXT,
    address TEXT,
    responsible_name TEXT,
    responsible_email TEXT,
    reference_link TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS licitation_dates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_id INTEGER,
    name TEXT,
    start_date TEXT,
    end_date TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS licitation_products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_id INTEGER,
    product_code TEXT,
    name TEXT,
    description TEXT,
    measure_unit TEXT,
    amount REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS licitation_requirements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_id INTEGER,
    name TEXT,
    description TEXT,
    type TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS licitation_files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_id INTEGER,
    path TEXT,
    vector_db_filter TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS proposals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_id INTEGER,
    company_id INTEGER,
    analysis TEXT,
    score INTEGER,
    file_path TEXT,
    file_name TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS requirements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    process_id INTEGER,
    section TEXT,
    key TEXT,
    met BOOLEAN,
    comment TEXT,
    proposal_id INTEGER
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


# New CRUD helpers
def create_user(email: str, password: str, role: str) -> int:
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    try:
        cur = conn.execute("INSERT INTO users(email, password, role) VALUES (?, ?, ?)", (email, password, role))
        conn.commit()
        return int(cur.lastrowid)
    finally:
        conn.close()


def create_company(ruc: str, owner_id: int | None = None) -> int:
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    try:
        cur = conn.execute(
            "INSERT OR IGNORE INTO company_profiles(ruc, user_id) VALUES (?, ?)",
            (ruc, owner_id),
        )
        conn.commit()
        if cur.lastrowid:
            return int(cur.lastrowid)
        cur = conn.execute("SELECT id FROM company_profiles WHERE ruc=?", (ruc,))
        row = cur.fetchone()
        return int(row[0]) if row else 0
    finally:
        conn.close()


def list_licitations(q: str | None = None):
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        base = "SELECT id, entity, code, status, created_at FROM licitations"
        params: list = []
        if q:
            base += " WHERE entity LIKE ? OR code LIKE ? OR status LIKE ?"
            params.extend([f"%{q}%", f"%{q}%", f"%{q}%"])
        base += " ORDER BY id DESC LIMIT 100"
        rows = list(conn.execute(base, params))
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_licitation(lic_id: int):
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.execute("SELECT * FROM licitations WHERE id=?", (lic_id,))
        r = cur.fetchone()
        return dict(r) if r else None
    finally:
        conn.close()


def create_licitation(payload: dict) -> int:
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    try:
        cur = conn.execute(
            """
            INSERT INTO licitations(entity, modality, code, status, object, reference_budget, country, province, city, canton, address, responsible_name, responsible_email, reference_link)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                payload.get("entity"), payload.get("modality"), payload.get("code"), payload.get("status"),
                payload.get("object"), payload.get("reference_budget"), payload.get("country"), payload.get("province"),
                payload.get("city"), payload.get("canton"), payload.get("address"), payload.get("responsible_name"),
                payload.get("responsible_email"), payload.get("reference_link"),
            ),
        )
        conn.commit()
        return int(cur.lastrowid)
    finally:
        conn.close()


def create_proposal(licitation_id: int, company_id: int, analysis: str, score: int = 0, file_path: str | None = None, file_name: str | None = None) -> int:
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    try:
        cur = conn.execute(
            "INSERT INTO proposals(licitation_id, company_id, analysis, score, file_path, file_name) VALUES (?, ?, ?, ?, ?, ?)",
            (licitation_id, company_id, analysis, int(score or 0), file_path, file_name),
        )
        conn.commit()
        return int(cur.lastrowid)
    finally:
        conn.close()


def save_requirements_from_eval(licitation_id: int, proposal_id: int, evaluation: dict):
    ensure_db()
    metrics = evaluation.get("metrics", {})
    comments = evaluation.get("comments", {})
    conn = sqlite3.connect(settings.DATABASE_PATH)
    try:
        rows = []
        for key, met in metrics.items():
            section = "legal" if key.startswith("is_") else ("technic" if key.startswith("has_") or key == "agrees_cond" else "economic")
            rows.append((licitation_id, key, comments.get(key, ""), section,))
        # Persist only the declarative licitation requirements catalog (not per-proposal meets) for now
        conn.executemany(
            "INSERT INTO licitation_requirements(licitation_id, name, description, type) VALUES (?, ?, ?, ?)",
            rows,
        )
        conn.commit()
    finally:
        conn.close()


def list_top_proposals(licitation_id: int, top_n: int = 5):
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        rows = list(
            conn.execute(
                """
                SELECT p.id, p.score, p.file_name, c.ruc, '' as company_name
                FROM proposals p
                JOIN company_profiles c ON c.id = p.company_id
                WHERE p.licitation_id = ?
                ORDER BY p.score DESC, c.ruc ASC
                LIMIT ?
                """,
                (licitation_id, top_n),
            )
        )
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_proposal_file_path(proposal_id: int) -> tuple[str | None, str | None]:
    ensure_db()
    conn = sqlite3.connect(settings.DATABASE_PATH)
    try:
        cur = conn.execute("SELECT file_path, file_name FROM proposals WHERE id=?", (proposal_id,))
        row = cur.fetchone()
        return (row[0], row[1]) if row else (None, None)
    finally:
        conn.close()

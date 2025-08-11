from __future__ import annotations
import sqlite3
from typing import List, Tuple

from app.config import settings
from app.database.migrations import SCHEMA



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

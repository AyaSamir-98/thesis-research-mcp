import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "data" / "papers.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS papers (
            id TEXT PRIMARY KEY,
            title TEXT,
            authors TEXT,
            year INTEGER,
            abstract TEXT,
            url TEXT,
            pdf_path TEXT,
            chapter TEXT,
            status TEXT DEFAULT 'to_read',
            notes TEXT,
            saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def save_paper(paper_id: str, title: str, authors: str, year: int,
               abstract: str, url: str, chapter: str,
               notes: str = "", pdf_path: str = "") -> str:
    init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        INSERT OR REPLACE INTO papers 
        (id, title, authors, year, abstract, url, pdf_path, chapter, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (paper_id, title, authors, year, abstract, url, pdf_path, chapter, notes))
    conn.commit()
    conn.close()
    return f"Saved: {title}"

def get_my_papers(chapter: str = None, status: str = None) -> list:
    init_db()
    conn = sqlite3.connect(DB_PATH)
    query = "SELECT * FROM papers WHERE 1=1"
    params = []
    if chapter:
        query += " AND chapter = ?"
        params.append(chapter)
    if status:
        query += " AND status = ?"
        params.append(status)
    rows = conn.execute(query, params).fetchall()
    conn.close()
    columns = ["id","title","authors","year","abstract","url","pdf_path","chapter","status","notes","saved_at"]
    return [dict(zip(columns, row)) for row in rows]
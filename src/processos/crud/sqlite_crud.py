from pathlib import Path
import sqlite3
from typing import Optional


class SQLiteCRUD:
    """CRUD simples usando sqlite para demonstração (nome compatível com import esperado)."""

    def __init__(self, db_path: Optional[str] = None):
        self.db_path = db_path or ":memory:"
        # garante diretório do arquivo se for path não-memory
        if self.db_path != ":memory:":
            Path(self.db_path).expanduser().parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(self.db_path)
        self._ensure_tables()

    def _ensure_tables(self):
        cur = self._conn.cursor()
        cur.execute(
            "CREATE TABLE IF NOT EXISTS kv (id INTEGER PRIMARY KEY AUTOINCREMENT, chave TEXT, valor TEXT)"
        )
        self._conn.commit()

    def create(self, chave: str, valor: str) -> int:
        cur = self._conn.cursor()
        cur.execute("INSERT INTO kv (chave, valor) VALUES (?, ?)", (chave, str(valor)))
        self._conn.commit()
        return cur.lastrowid

    def read(self, chave: str) -> Optional[str]:
        cur = self._conn.cursor()
        cur.execute("SELECT valor FROM kv WHERE chave = ? ORDER BY id DESC LIMIT 1", (chave,))
        row = cur.fetchone()
        return row[0] if row else None

    def update(self, chave: str, valor: str) -> None:
        cur = self._conn.cursor()
        cur.execute("UPDATE kv SET valor = ? WHERE chave = ?", (str(valor), chave))
        self._conn.commit()

    def delete(self, chave: str) -> None:
        cur = self._conn.cursor()
        cur.execute("DELETE FROM kv WHERE chave = ?", (chave,))
        self._conn.commit()

    def execute_query(self, query: str):
        cur = self._conn.cursor()
        cur.execute(query)
        rows = cur.fetchall()
        self._conn.commit()
        return rows
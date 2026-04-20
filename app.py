"""
Capítulo 7 - Deploy na nuvem

Mesmo mural, agora preparado para subir na internet.
Mudanças-chave em relação ao cap 6:
  - DATABASE_URL vem de variável de ambiente (SQLite local, Postgres em prod)
  - SECRET_KEY vem de variável de ambiente (nunca commitar segredos!)
  - Porta vem de PORT (plataformas tipo Render/Railway definem isso)
  - Gunicorn como servidor de produção (não usar app.run em prod)

Rodar local:
  pip install -r requirements.txt
  python app.py

Rodar como em produção (com gunicorn):
  gunicorn app:app
"""

import os
import sqlite3
from flask import Flask, request, render_template, redirect, url_for, abort

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "troque-isso-em-producao")

# Em produção, use Postgres via DATABASE_URL. Local, cai no SQLite.
BANCO = os.environ.get("DATABASE_URL", "mural.db")


def conectar():
    con = sqlite3.connect(BANCO)
    con.row_factory = sqlite3.Row
    return con


def criar_tabela():
    with conectar() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS recados (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                autor TEXT NOT NULL,
                mensagem TEXT NOT NULL
            )
        """)


@app.get("/")
def index():
    with conectar() as con:
        recados = con.execute("SELECT * FROM recados ORDER BY id DESC").fetchall()
    return render_template("index.html", recados=recados)


@app.post("/salvar")
def salvar():
    with conectar() as con:
        con.execute(
            "INSERT INTO recados (autor, mensagem) VALUES (?, ?)",
            (request.form["autor"], request.form["mensagem"]),
        )
    return redirect(url_for("index"))


@app.post("/deletar/<int:id_>")
def deletar(id_):
    with conectar() as con:
        con.execute("DELETE FROM recados WHERE id=?", (id_,))
    return redirect(url_for("index"))


criar_tabela()

if __name__ == "__main__":
    porta = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=porta)

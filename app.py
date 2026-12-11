"""Aplicación Flask de la práctica DevSecOps (S&S Trixie)."""
import os

import pymysql
from flask import Flask, jsonify, render_template_string

# Cambia este texto para la prueba en directo: commit + push a main y lo despliega el pipeline
MENSAJE = "DevSecOps en sauron: cambio desplegado automáticamente"
VERSION = os.getenv("APP_VERSION", "dev")

PLANTILLA = """<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>DevSecOps Trixie</title>
<style>body{font-family:sans-serif;max-width:40rem;margin:4rem auto;text-align:center}</style>
</head><body>
<h1>{{ mensaje }}</h1>
<p>Versión (commit): <code>{{ version }}</code></p>
<p>Visitas registradas en MariaDB: {{ visitas if visitas is not none else "sin base de datos" }}</p>
</body></html>"""


def contar_visita():
    """Guarda una visita en MariaDB y devuelve el total (None si no hay BD)."""
    if not os.getenv("DB_HOST"):
        return None
    try:
        con = pymysql.connect(
            host=os.environ["DB_HOST"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            database=os.environ["DB_NAME"],
            connect_timeout=3,
            autocommit=True,
        )
        with con, con.cursor() as cur:
            cur.execute(
                "CREATE TABLE IF NOT EXISTS visitas ("
                "id INT AUTO_INCREMENT PRIMARY KEY, "
                "fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"
            )
            cur.execute("INSERT INTO visitas () VALUES ()")
            cur.execute("SELECT COUNT(*) FROM visitas")
            return cur.fetchone()[0]
    except pymysql.MySQLError:
        return None


def create_app():
    app = Flask(__name__)

    @app.get("/")
    def index():
        return render_template_string(
            PLANTILLA, mensaje=MENSAJE, version=VERSION, visitas=contar_visita()
        )

    @app.get("/health")
    def health():
        return jsonify(status="ok", version=VERSION), 200

    return app


app = create_app()

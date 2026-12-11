# Imagen propia sobre Debian 13 (trixie) en versión slim
FROM debian:trixie-slim

LABEL org.opencontainers.image.source="https://github.com/leinadesp/devsecops-flask" \
      org.opencontainers.image.description="Flask DevSecOps - S&S Trixie"

ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION} \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:${PATH}"

# Paquetes mínimos, sin recomendados y limpiando la caché de apt en la misma capa.
# Las versiones de apt las fija la propia rama estable de Debian (trixie-security).
# hadolint ignore=DL3008
RUN apt-get update \
 && apt-get install -y --no-install-recommends python3 python3-venv \
 && rm -rf /var/lib/apt/lists/* \
 && python3 -m venv /opt/venv \
 && useradd --system --uid 10001 --no-create-home --shell /usr/sbin/nologin appuser

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# El código es de root y solo lectura para appuser
COPY app.py .

USER 10001
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD ["python3", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)"]
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "--access-logfile", "-", "app:app"]

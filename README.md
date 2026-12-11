# devsecops-flask

Despliegue seguro de una aplicación Flask en sauron (Debian 13) con GitHub Actions:
lint (ruff + Hadolint) → test (pytest) → build (GHCR: SHA + latest) → scan (Trivy, CRITICAL) → deploy (SSH + curl).

- App: https://app.trixieando.es · Salud: https://app.trixieando.es/health
- Proxy inverso: Caddy con HTTPS automático (Let's Encrypt)
- Adminer y Portainer solo en 127.0.0.1 (acceso por túnel SSH)
- Bastionado reproducible: `ansible/site.yml`

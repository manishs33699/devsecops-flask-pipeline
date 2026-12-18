# Automated CI/CD & Container Security Pipeline (DevSecOps)

![DevSecOps Pipeline](https://github.com/manishs33699/devsecops-flask-pipeline/actions/workflows/devsecops.yml/badge.svg)


A production-ready **DevSecOps CI/CD pipeline** demonstrating automated secret scanning, container hardening, vulnerability auditing, and health-checked deployment using **Docker** and **GitHub Actions**.

## Key Security & DevOps Features
- **Secret Scanning (Gitleaks):** Scans commit history on every push to block hardcoded API keys or credentials.
- **Container Hardening:** Runs the Python/Gunicorn service inside a minimal `python:3.11-slim` image using a **non-root user (`appuser`)**.
- **Vulnerability Scanning (Aqua Trivy):** Scans OS packages and Python libraries inside the built Docker image for `HIGH` and `CRITICAL` CVEs.
- **Zero-Hardcoded Secrets:** Injects runtime secrets securely via encrypted **GitHub Actions Secrets** and environment variables.
- **Automated Smoke Testing:** Spins up the built container in CI and verifies the `/health` endpoint before passing the build.

## Run Locally
```bash
docker build -t devsecops-flask-app .
docker run -p 5000:5000 -e APP_ENV=local devsecops-flask-app

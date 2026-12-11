# Cloud Resume Challenge — Feres Douik

A cloud-hosted developer resume deployed on a Vultr Ubuntu VPS.

## Live Demo
https://feres-resume.duckdns.org

## Technology Stack
- HTML, CSS, JavaScript
- Python 3.12 and FastAPI
- SQLite
- Nginx
- Docker and Docker Compose
- Vultr Ubuntu VPS
- Let's Encrypt and Certbot
- Pytest
- GitHub Actions CI/CD

## Features
- Responsive developer resume
- Persistent visitor counter
- REST API
- Dockerized backend
- HTTPS
- Automated tests
- Automatic deployment through GitHub Actions

## API Endpoints
- GET /api/health
- GET /api/visits
- POST /api/visits

## Deployment
GitHub Actions runs tests, builds the Docker image, and deploys the website and API to the Vultr VPS after a successful push to the main branch.

## Author
Feres Douik — Full-Stack Developer
GitHub: https://github.com/feresdouik

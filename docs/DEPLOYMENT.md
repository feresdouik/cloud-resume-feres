# Deployment Guide

## Requirements
- Ubuntu 24.04 VPS
- Domain pointing to the VPS
- SSH access

## Server setup
Clone the repository and run:

```bash
sudo bash scripts/setup-ubuntu.sh
```

## Start the API
From the project directory:

```bash
docker compose up -d --build api
```

## Verify
```bash
curl http://127.0.0.1:8000/api/health
curl http://127.0.0.1:8000/api/visits
```

## HTTPS
Configure Nginx to serve the frontend and proxy /api/ to port 8000. Use Certbot to enable HTTPS.

## CI/CD
Configure VULTR_HOST, VULTR_USER and VULTR_SSH_KEY as GitHub repository secrets. GitHub Actions runs tests and deploys changes pushed to main.

## Database
SQLite data is stored persistently at /opt/cloud-resume-api/visitors.db. Back it up regularly and never overwrite it during deployment.


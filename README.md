# Recon API

![Python](https://img.shields.io/badge/Python-3.14-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.1.0-teal)
![License](https://img.shields.io/badge/License-MIT-green)

A FastAPI-based security reconnaissance tool that combines DNS enumeration, port scanning, HTTP security header auditing, and log-based brute-force detection into a single authenticated REST API.

## Features

- **DNS Lookup** (`/dns/{domain}`) — resolves A, MX, NS, and TXT records
- **Port Scanner** (`/scan/{ip}`) — checks common ports for open services
- **Header Auditor** (`/headers/{url}`) — scores a site against 6 critical security headers
- **Log Analyzer** (`/logs`) — detects brute-force IPs from raw log entries

All endpoints are protected with API key authentication and validated with Pydantic models.

## Tech Stack

Python 3.14 · FastAPI · Pydantic · Uvicorn

## Setup

\`\`\`bash
git clone https://github.com/Corazonpirate27/recon-api.git
cd recon-api
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
\`\`\`

Then open `http://127.0.0.1:8000/docs` for the interactive Swagger UI.

## What I Learned

Building this taught me FastAPI routing, dependency injection for authentication, Pydantic data validation, and how to structure a multi-router API the way production security tools are built.

## License

MIT

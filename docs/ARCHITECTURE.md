# Small Business Management System (SBMS) — Technical Blueprint

## 1. High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                      CLIENT LAYER                       │
│  ┌─────────────────────────────────────────────────┐    │
│  │           React SPA (Vite + TypeScript)         │    │
│  │  ┌───────┐ ┌─────┐ ┌─────────┐ ┌───────────┐   │    │
│  │  │Dashbrd│ │ CRM │ │Inventory│ │Sales/Invce│   │    │
│  │  └───────┘ └─────┘ └─────────┘ └───────────┘   │    │
│  │  ┌───────────┐ ┌──────────┐                      │    │
│  │  │  Expenses  │ │ HR/Users │                      │    │
│  │  └───────────┘ └──────────┘                      │    │
│  └─────────────────────┬───────────────────────────┘    │
│                        │ HTTPS / JWT                     │
├────────────────────────┼────────────────────────────────┤
│                   API GATEWAY (Nginx)                    │
├────────────────────────┼────────────────────────────────┤
│                   BACKEND LAYER                          │
│  ┌─────────────────────▼───────────────────────────┐    │
│  │         Django REST Framework (Python 3.12)     │    │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────────┐    │    │
│  │  │Auth/JWT  │ │  Serial- │ │  Permission   │    │    │
│  │  │(SimpleJWT)│ │  izers   │ │  (RBAC)       │    │    │
│  │  └──────────┘ └──────────┘ └──────────────┘    │    │
│  │  ┌──────────────────────────────────────────┐   │    │
│  │  │  Django Apps: dashboard | crm | inventory │   │    │
│  │  │  sales | expenses | users                 │   │    │
│  │  └──────────────────────────────────────────┘   │    │
│  └─────────────────────┬───────────────────────────┘    │
│                        │ ORM (psycopg2)                  │
├────────────────────────┼────────────────────────────────┤
│                   DATA LAYER                             │
│  ┌─────────────────────▼───────────────────────────┐    │
│  │              PostgreSQL 16                       │    │
│  │  Encrypted at rest (LUKS / pgcrypto)            │    │
│  └─────────────────────────────────────────────────┘    │
│  ┌─────────────────────────────────────────────────┐    │
│  │          Redis (Cache + Celery Broker)          │    │
│  └─────────────────────────────────────────────────┘    │
│  ┌─────────────────────────────────────────────────┐    │
│  │       MinIO / S3 (Receipt & Invoice storage)    │    │
│  └─────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

## 2. Tech Stack

| Layer       | Technology                          |
|-------------|-------------------------------------|
| Frontend    | React 18 + TypeScript + Vite        |
| UI Library  | Ant Design 5                        |
| State       | Zustand + React Query               |
| Backend     | Django 5 + Django REST Framework    |
| Auth        | SimpleJWT (access + refresh tokens) |
| Database    | PostgreSQL 16                       |
| Cache       | Redis 7                             |
| Task Queue  | Celery + Redis broker               |
| Storage     | MinIO (S3-compatible)               |
| Container   | Docker Compose                      |
| Reverse Prx | Nginx                               |

## 3. Deployment Roadmap

### Phase 1: Local Development
```bash
docker compose -f docker/docker-compose.yml up -d
# Backend: http://localhost:8000/api/
# Frontend: http://localhost:5173
```

### Phase 2: Staging
- Push to GitHub → CI builds Docker images → deploys to staging VPS
- Use `docker compose -f docker-compose.staging.yml` with TLS via Let's Encrypt

### Phase 3: Production
- Deploy to cloud (AWS/GCP/DigitalOcean)
- RDS for PostgreSQL, ElastiCache for Redis, S3 for file storage
- Nginx reverse proxy with SSL termination
- Health checks + auto-restart via Docker restart policies
- Database backups: daily pg_dump to S3 with 30-day retention

### Container Architecture
```
┌─ docker-compose.yml ─────────────────────┐
│  nginx (reverse proxy, port 80/443)      │
│  backend (Django + gunicorn, port 8000)  │
│  frontend (Node serve, port 3000)        │
│  db (PostgreSQL 16, port 5432)           │
│  redis (Redis 7, port 6379)              │
│  celery (async tasks)                    │
│  minio (file storage, port 9000)         │
└──────────────────────────────────────────┘
```

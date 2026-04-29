# Small Business Management System (SBMS)

A modular, containerized management system for small businesses covering CRM, inventory, sales, expenses, and HR — built with Django + React.

## Quick Start

### 1. Clone & Configure
```bash
cd sbms
cp backend/.env.example backend/.env
# Edit backend/.env with your settings
```

### 2. Run with Docker
```bash
docker compose -f docker/docker-compose.yml up -d
```

This starts:
- **Backend** → `http://localhost:8000` (Django + DRF)
- **Frontend** → `http://localhost:3000` (React + Ant Design)
- **PostgreSQL** → `localhost:5432`
- **Redis** → `localhost:6379`
- **MinIO** → `http://localhost:9000` (S3-compatible storage)

### 3. Create Admin User
```bash
docker compose -f docker/docker-compose.yml exec backend python manage.py createsuperuser
```

### 4. Access
- **App:** `http://localhost:3000`
- **API Docs:** `http://localhost:8000/api/docs/`
- **Admin:** `http://localhost:8000/admin/`

## Architecture

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full architecture diagram and tech stack.

## Database Schema

See [docs/DATABASE_SCHEMA.md](docs/DATABASE_SCHEMA.md) for the ERD and table definitions.

## API Reference

See [docs/API_ENDPOINTS.md](docs/API_ENDPOINTS.md) for all REST endpoints.

## Modules

| Module | Description |
|--------|-------------|
| **Dashboard** | KPI overview — revenue, expenses, profit, sales trends |
| **CRM** | Customer contacts, lead pipeline, interaction history |
| **Inventory** | Products, categories, stock tracking, low-stock alerts |
| **Sales** | Orders, invoices, payments, tax calculation |
| **Expenses** | Expense logging, receipt upload, approval workflow |
| **Users** | RBAC (Admin/Manager/Staff), JWT auth |

## RBAC Roles

| Role | Capabilities |
|------|-------------|
| **Admin** | Full access, user management, system config |
| **Manager** | CRUD all modules, approve/reject expenses |
| **Staff** | Create records, view own data, limited edits |

## Project Structure

```
sbms/
├── backend/
│   ├── sbms/              # Django project settings
│   ├── apps/
│   │   ├── users/         # Auth + RBAC
│   │   ├── dashboard/     # KPI aggregation
│   │   ├── crm/           # Customer management
│   │   ├── inventory/     # Products & stock
│   │   ├── sales/         # Orders, invoices, payments
│   │   └── expenses/      # Expense tracking
│   ├── manage.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── api/           # Axios client
│   │   ├── stores/        # Zustand state
│   │   ├── layouts/       # Main layout with sidebar
│   │   └── pages/         # Dashboard, Login, etc.
│   ├── package.json
│   └── Dockerfile
├── docker/
│   └── docker-compose.yml
└── docs/
    ├── ARCHITECTURE.md
    ├── DATABASE_SCHEMA.md
    └── API_ENDPOINTS.md
```

## Development (without Docker)

```bash
# Backend
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver

# Frontend
cd frontend
npm install
npm run dev
```

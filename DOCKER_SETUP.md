# Docker Setup Guide

## Quick Start

### Step 1: Create .env file

From the **root directory** (not backend), create a `.env` file:

**Windows PowerShell:**
```powershell
Copy-Item env.template .env
```

**Windows CMD:**
```cmd
copy env.template .env
```

**Linux/Mac:**
```bash
cp env.template .env
```

Then edit `.env` and add your OPENAI_API_KEY (it should already be there if you added it to env.template).

### Step 2: Start Docker Services

From the **root directory**:

```bash
docker-compose up -d --build
```

This will:
- Build and start PostgreSQL database
- Build and start the backend API
- Build and start the frontend

### Step 3: Run Database Migrations

Once services are running:

```bash
docker-compose exec backend alembic upgrade head
```

Or if Alembic isn't set up yet, you can apply the schema directly:

```bash
docker-compose exec -T db psql -U postgres -d clooney_db < backend/schema.sql
```

### Step 4: Verify Services

Check if services are running:
```bash
docker-compose ps
```

You should see:
- `db` (PostgreSQL) - port 5432
- `backend` - port 8000
- `frontend` - port 3000

### Access Points

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **Database**: localhost:5432

## Troubleshooting

### Services not starting

```bash
# Check logs
docker-compose logs

# Check specific service logs
docker-compose logs backend
docker-compose logs frontend
docker-compose logs db
```

### Rebuild services

```bash
docker-compose down
docker-compose up -d --build
```

### Stop services

```bash
docker-compose down
```

### View running containers

```bash
docker-compose ps
```


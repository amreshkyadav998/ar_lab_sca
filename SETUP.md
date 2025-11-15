# Clooney - Complete Setup Guide

This guide will walk you through setting up and running the Clooney web app cloning agent from scratch.

## Prerequisites

Before starting, ensure you have the following installed:

- **Node.js** 18+ and npm/yarn
- **Python** 3.10 or higher
- **PostgreSQL** 14+ (or use Docker)
- **Docker** and **Docker Compose** (optional, recommended)
- **Git**

## Step-by-Step Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd scaler_ai_lab
```

### 2. Environment Configuration

Create a `.env` file in the root directory based on `env.template`:

```bash
# For Windows
copy env.template .env

# For Linux/Mac
cp env.template .env
```

Edit the `.env` file and add your API keys:

```env
# LLM Configuration (Required)
OPENAI_API_KEY=your_openai_api_key_here
# OR
ANTHROPIC_API_KEY=your_anthropic_api_key_here
LLM_PROVIDER=openai

# Database Configuration
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/clooney_db

# Frontend Configuration
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 3. Database Setup

#### Option A: Using Docker (Recommended)

The Docker Compose setup includes PostgreSQL:

```bash
docker-compose up -d db
```

Wait for the database to be ready (about 10-15 seconds), then proceed to migrations.

#### Option B: Local PostgreSQL

1. Install PostgreSQL if not already installed
2. Create a database:

```bash
psql -U postgres
CREATE DATABASE clooney_db;
\q
```

### 4. Backend Setup

#### Step 4.1: Create Virtual Environment

```bash
cd backend

# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### Step 4.2: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 4.3: Run Database Migrations

```bash
# Initialize Alembic (if not already done)
alembic init alembic

# Create initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

Alternatively, you can run the SQL schema directly:

```bash
psql -U postgres -d clooney_db -f schema.sql
```

#### Step 4.4: Start Backend Server

```bash
uvicorn main:app --reload --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc

### 5. Frontend Setup

#### Step 5.1: Install Dependencies

Open a new terminal:

```bash
cd frontend
npm install
```

#### Step 5.2: Install Playwright (for testing)

```bash
npx playwright install --with-deps
```

#### Step 5.3: Start Frontend Server

```bash
npm run dev
```

The frontend will be available at: http://localhost:3000

### 6. Agent Setup (Optional)

If you want to use the agent to analyze and generate code:

```bash
cd agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the agent
python main.py --target asana --pages home projects tasks --mode full
```

## Running with Docker (Complete Setup)

If you prefer to run everything with Docker:

### Step 1: Create .env file

As described in step 2 above.

### Step 2: Build and Start Services

```bash
docker-compose up --build
```

This will start:
- PostgreSQL database (port 5432)
- Backend API (port 8000)
- Frontend (port 3000)

### Step 3: Run Migrations

In a separate terminal, run migrations:

```bash
docker-compose exec backend alembic upgrade head
```

Or apply the schema directly:

```bash
docker-compose exec db psql -U postgres -d clooney_db -f /app/schema.sql
```

## Verification

### Test Backend API

```bash
# Health check
curl http://localhost:8000/health

# Get projects
curl http://localhost:8000/api/v1/projects
```

### Test Frontend

1. Open http://localhost:3000 in your browser
2. Navigate to:
   - http://localhost:3000/home
   - http://localhost:3000/projects
   - http://localhost:3000/tasks

### Run Tests

#### Backend Tests

```bash
cd backend
pytest tests/ -v
```

#### Frontend Visual Tests

```bash
cd frontend
npm run test:visual
```

#### Frontend CSS Tests

```bash
cd frontend
npm run test:css
```

## Common Issues and Solutions

### Issue: Database Connection Error

**Solution:**
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Verify database exists: `psql -U postgres -l | grep clooney_db`

### Issue: Port Already in Use

**Solution:**
- Backend (8000): `lsof -ti:8000 | xargs kill` (Mac/Linux) or `netstat -ano | findstr :8000` (Windows)
- Frontend (3000): `lsof -ti:3000 | xargs kill` (Mac/Linux) or change port in package.json

### Issue: Playwright Installation Fails

**Solution:**
```bash
npx playwright install --with-deps
# Or on Linux, install system dependencies first
```

### Issue: Module Not Found Errors

**Solution:**
- Ensure virtual environment is activated (backend)
- Run `npm install` again (frontend)
- Check that all dependencies are listed in requirements.txt/package.json

### Issue: Alembic Migration Errors

**Solution:**
- Ensure database is created
- Check DATABASE_URL is correct
- Try running schema.sql directly: `psql -U postgres -d clooney_db -f schema.sql`

### Issue: CORS Errors

**Solution:**
- Verify NEXT_PUBLIC_API_URL in frontend .env
- Check CORS settings in backend/main.py
- Ensure backend is running before frontend

## Development Workflow

### Making Changes

1. **Backend Changes:**
   - Modify code in `backend/app/`
   - Run tests: `pytest tests/ -v`
   - The server will auto-reload with `--reload` flag

2. **Frontend Changes:**
   - Modify code in `frontend/src/`
   - The dev server will auto-reload
   - Run tests: `npm run test:visual && npm run test:css`

3. **Database Changes:**
   - Modify models in `backend/app/models/models.py`
   - Create migration: `alembic revision --autogenerate -m "Description"`
   - Apply: `alembic upgrade head`

### Testing Workflow

1. Run all backend tests: `cd backend && pytest -v`
2. Run visual tests: `cd frontend && npm run test:visual`
3. Run CSS assertions: `cd frontend && npm run test:css`
4. Manual testing: Visit http://localhost:3000

## Project Structure

```
scaler_ai_lab/
├── agent/              # Cloning agent system
│   ├── analyzers/      # Analysis modules
│   ├── generators/     # Code generation
│   └── utils/          # Utilities
├── backend/            # FastAPI backend
│   ├── app/            # Application code
│   ├── tests/          # Test files
│   └── alembic/        # Database migrations
├── frontend/           # Next.js frontend
│   ├── src/            # Source code
│   └── tests/          # Test files
├── docker-compose.yml  # Docker orchestration
├── env.template        # Environment template
└── README.md           # Main documentation
```

## Next Steps

1. **Configure LLM API Key:** Add your OpenAI or Anthropic API key to .env
2. **Run the Agent:** Test the cloning agent on Asana pages
3. **Customize:** Modify components and APIs as needed
4. **Deploy:** Set up production deployment (see README.md for details)

## Support

If you encounter issues:
1. Check the error messages carefully
2. Verify all prerequisites are installed
3. Ensure environment variables are set correctly
4. Check logs for detailed error information

For detailed API documentation, visit http://localhost:8000/api/docs once the backend is running.


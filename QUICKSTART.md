# Quick Start Guide - Clooney

Get up and running with Clooney in 5 minutes!

## Prerequisites Checklist

- [ ] Node.js 18+ installed
- [ ] Python 3.10+ installed
- [ ] PostgreSQL installed (or Docker)
- [ ] Docker & Docker Compose (optional)
- [ ] OpenAI or Anthropic API key

## Step 1: Clone and Setup (1 minute)

```bash
git clone <repository-url>
cd scaler_ai_lab
cp env.template .env
```

Edit `.env` and add your API key:
```env
OPENAI_API_KEY=your_key_here
LLM_PROVIDER=openai
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/clooney_db
```

## Step 2: Start with Docker (2 minutes) ⚡ Recommended

```bash
# Start all services
docker-compose up --build

# In another terminal, run migrations
docker-compose exec backend alembic upgrade head
```

**Done!** Access:
- Frontend: http://localhost:3000
- API: http://localhost:8000
- Docs: http://localhost:8000/api/docs

## Step 2 Alternative: Manual Setup (3 minutes)

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Setup database (ensure PostgreSQL is running)
alembic upgrade head

# Start server
uvicorn main:app --reload --port 8000
```

### Frontend (New Terminal)

```bash
cd frontend
npm install
npx playwright install
npm run dev
```

## Step 3: Verify (1 minute)

### Test Backend
```bash
curl http://localhost:8000/health
curl http://localhost:8000/api/v1/projects
```

### Test Frontend
Open http://localhost:3000 in your browser and navigate to:
- http://localhost:3000/home
- http://localhost:3000/projects
- http://localhost:3000/tasks

## Step 4: Run Tests (Optional)

### Frontend Tests
```bash
cd frontend
npm run test:visual    # Visual regression
npm run test:css       # CSS assertions
```

### Backend Tests
```bash
cd backend
pytest tests/ -v
```

## Step 5: Run the Agent (Optional)

```bash
cd agent
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py --target asana --pages home projects tasks --mode full
```

## Troubleshooting

**Database connection error?**
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Create database: `createdb clooney_db`

**Port already in use?**
- Backend: Change port in `uvicorn` command
- Frontend: Change port in `package.json` scripts

**Missing dependencies?**
- Backend: `pip install -r requirements.txt`
- Frontend: `npm install`

**API key errors?**
- Verify API key in .env
- Check API provider quota

## Next Steps

- 📖 Read [SETUP.md](./SETUP.md) for detailed instructions
- 🤖 Learn about the agent in [AGENT_USAGE.md](./AGENT_USAGE.md)
- 📊 See [PROJECT_SUMMARY.md](./PROJECT_SUMMARY.md) for architecture
- 📚 Check [README.md](./README.md) for full documentation

## Need Help?

1. Check error messages carefully
2. Verify all prerequisites are installed
3. Ensure environment variables are set
4. Review logs for detailed errors

---

**That's it!** You're ready to use Clooney. 🚀


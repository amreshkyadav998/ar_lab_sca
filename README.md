# Clooney - Web App Cloning Agent

An agentic system that automates the replication of web applications with high fidelity, focusing on Asana's Home, Projects, and Tasks pages.

## 🎯 Overview

Clooney is an intelligent agent that can:
- **Analyze** web applications through scraping and API inspection
- **Replicate** pixel-perfect UI/UX with React/Next.js and Tailwind
- **Clone** backend APIs with FastAPI, including routes, schemas, and business logic
- **Test** the replica using Playwright visual testing and CSS assertions
- **Document** everything with OpenAPI specs and database schemas

## 📋 Features

### Part A: Frontend Replication
- ✅ Pixel-perfect UI replication using React/Next.js & Tailwind
- ✅ Visual testing with Playwright (with dynamic data masking)
- ✅ CSS property value assertions for computed styles
- ✅ Mock data support for UI-only replication
- ✅ Quantification of replica exactness percentage

### Part B: Backend Replication
- ✅ FastAPI backend with comprehensive routes
- ✅ OpenAPI specifications (api.yml)
- ✅ Database schema with migrations (schema.sql)
- ✅ Exhaustive test cases for all API endpoints
- ✅ Dockerized setup

## 🚀 Quick Start

For detailed setup instructions, see [SETUP.md](./SETUP.md).

### Prerequisites

- Node.js 18+ and npm/yarn
- Python 3.10+
- PostgreSQL 14+ (or use Docker)
- Docker and Docker Compose (optional, recommended)
- Playwright (installed automatically)
- OpenAI API key or compatible LLM API key

### Quick Installation

1. **Clone and setup:**
```bash
git clone <repository-url>
cd scaler_ai_lab
cp env.template .env
# Edit .env and add your API keys
```

2. **Using Docker (Recommended):**
```bash
docker-compose up --build
# In another terminal, run migrations:
docker-compose exec backend alembic upgrade head
```

3. **Manual Setup:**

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm install
npx playwright install
npm run dev
```

**Agent (Optional):**
```bash
cd agent
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py --target asana --pages home projects tasks --mode full
```

### Access Points

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/api/docs

## 🔧 Usage

### Running the Cloning Agent

The agent can be run in different modes:

1. **Full Replication (Frontend + Backend):**
```bash
cd agent
python main.py --target asana --mode full --pages home projects tasks
```

2. **Frontend Only:**
```bash
python main.py --target asana --mode frontend --pages home projects tasks
```

3. **Backend Only:**
```bash
python main.py --target asana --mode backend --pages home projects tasks
```

### Analysis Phase

The agent will:
1. Scrape the target web application
2. Inspect API endpoints and responses
3. Capture CSS styles and layout information
4. Analyze business logic and edge cases

### Generation Phase

The agent will:
1. Generate React/Next.js components with Tailwind CSS
2. Create FastAPI routes and schemas
3. Generate database migrations
4. Create test cases

### Testing

**Visual Testing:**
```bash
cd frontend
npm run test:visual
```

**CSS Assertions:**
```bash
npm run test:css
```

**API Tests:**
```bash
cd backend
pytest tests/ -v
```

## 📁 Project Structure

```
scaler_ai_lab/
├── agent/                 # Core cloning agent
│   ├── main.py           # Main agent entry point
│   ├── analyzers/        # Analysis modules
│   ├── generators/       # Code generation modules
│   └── utils/            # Utility functions
├── frontend/             # React/Next.js application
│   ├── src/
│   ├── tests/
│   └── playwright.config.js
├── backend/              # FastAPI backend
│   ├── app/
│   ├── tests/
│   ├── migrations/
│   └── schema.sql
├── docker-compose.yml    # Docker orchestration
├── .env.template         # Environment variable template
└── README.md            # This file
```

## 🔐 Environment Variables

Create a `.env` file based on `.env.template`:

```env
# LLM Configuration
OPENAI_API_KEY=your_openai_api_key
# Or use other providers
ANTHROPIC_API_KEY=your_anthropic_key
LLM_PROVIDER=openai  # openai, anthropic, etc.

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/clooney_db

# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000

# Asana (for analysis)
ASANA_ACCESS_TOKEN=your_asana_token  # Optional, for direct API access
```

## 🧪 Testing

### Visual Testing

The visual tests compare screenshots of the replica against the original:

```bash
cd frontend
npm run test:visual
```

### CSS Assertions

Verify CSS properties match exactly:

```bash
npm run test:css
```

### API Tests

Comprehensive test suite covering all endpoints:

```bash
cd backend
pytest tests/ -v --cov
```

## 📊 Evaluation Metrics

The system provides metrics for:
- **UI Exactness**: Percentage of pixel-perfect match
- **CSS Compliance**: Percentage of CSS properties matching
- **API Coverage**: Number of endpoints replicated
- **Test Coverage**: Percentage of code covered by tests

## 🤝 Development

### Adding New Features

1. Update the agent analyzers for new analysis capabilities
2. Extend generators for new code patterns
3. Add tests for new functionality

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📝 Notes

- The agent requires internet access to analyze target applications
- API rate limits may apply when scraping/analyzing
- Some dynamic content may require manual adjustment
- The replica uses mock data by default (can be configured to use real APIs)

## 🐛 Troubleshooting

### Common Issues

1. **Playwright not installing:**
   ```bash
   npx playwright install --with-deps
   ```

2. **Database connection errors:**
   - Check DATABASE_URL in .env
   - Ensure PostgreSQL is running

3. **API key errors:**
   - Verify API key in .env
   - Check API provider quota

## 📄 License

This project is part of an assignment submission.

## 🙏 Acknowledgments

- Asana for providing the target application
- OpenAI/Anthropic for LLM APIs
- Playwright team for visual testing tools


# Clooney - Project Summary

## Overview

Clooney is a comprehensive web app cloning agent that can automatically replicate web applications with high fidelity. This project implements both **Part A (Frontend Replication)** and **Part B (Backend Replication)** as specified in the requirements.

## Project Structure

```
scaler_ai_lab/
├── agent/                    # Core cloning agent system
│   ├── main.py              # Main entry point
│   ├── analyzers/           # Web analysis modules
│   │   └── asana_analyzer.py
│   ├── generators/          # Code generation modules
│   │   ├── frontend_generator.py
│   │   └── backend_generator.py
│   └── utils/               # Utility functions
│       ├── config.py
│       ├── logger.py
│       ├── llm_client.py    # LLM integration (OpenAI/Anthropic)
│       └── scraper.py       # Web scraping with Playwright
│
├── frontend/                 # React/Next.js Frontend (Part A)
│   ├── src/
│   │   ├── app/             # Next.js app router
│   │   │   ├── home/
│   │   │   ├── projects/
│   │   │   └── tasks/
│   │   ├── components/      # React components
│   │   │   ├── pages/       # Page components
│   │   │   └── shared/      # Reusable components
│   │   ├── lib/             # Utilities
│   │   └── styles/          # Global styles
│   ├── tests/               # Test files
│   │   ├── visual.spec.ts   # Visual regression tests
│   │   └── css-assertions.spec.ts  # CSS property tests
│   ├── playwright.config.ts # Playwright configuration
│   └── tailwind.config.ts   # Tailwind CSS configuration
│
├── backend/                  # FastAPI Backend (Part B)
│   ├── app/
│   │   ├── api/             # API routes
│   │   │   └── v1/
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── crud/            # CRUD operations
│   │   └── db/              # Database configuration
│   ├── tests/               # Test files
│   │   ├── test_api.py      # Exhaustive API tests
│   │   └── conftest.py      # Test fixtures
│   ├── alembic/             # Database migrations
│   ├── schema.sql           # Database schema
│   └── api.yml              # OpenAPI specification
│
├── docker-compose.yml        # Docker orchestration
├── env.template              # Environment variable template
├── README.md                 # Main documentation
├── SETUP.md                  # Detailed setup guide
└── AGENT_USAGE.md            # Agent usage guide
```

## Key Features Implemented

### Part A: Frontend Replication ✅

1. **React/Next.js Application**
   - Next.js 14 with App Router
   - TypeScript for type safety
   - Tailwind CSS for styling

2. **Pixel-Perfect UI**
   - Home, Projects, and Tasks pages implemented
   - Exact color matching (#3a258e primary, #5e6ad2 secondary)
   - Responsive layouts
   - Component-based architecture

3. **Visual Testing with Playwright**
   - Visual regression tests
   - Dynamic content masking
   - Screenshot comparison
   - Baseline generation

4. **CSS Assertions**
   - Computed style verification
   - Exact color code matching
   - Property value assertions
   - Theme variable validation

### Part B: Backend Replication ✅

1. **FastAPI Backend**
   - RESTful API implementation
   - Type-safe with Pydantic schemas
   - Comprehensive route handlers

2. **Database Schema**
   - PostgreSQL schema (schema.sql)
   - Alembic migrations
   - Proper relationships and indexes

3. **OpenAPI Specification**
   - Complete API documentation (api.yml)
   - Request/response schemas
   - Endpoint descriptions

4. **Exhaustive Test Cases**
   - Edge case testing (empty, null, very long strings)
   - Special character handling
   - Validation testing
   - Error handling verification

5. **Docker Setup**
   - Multi-stage Dockerfiles
   - Docker Compose orchestration
   - Environment configuration

## Testing Coverage

### Frontend Tests

- **Visual Regression**: 3 pages (home, projects, tasks)
- **CSS Assertions**: 8+ property checks
- **Dynamic Content Masking**: Automatic hiding of time-sensitive data

### Backend Tests

- **User Tests**: 8+ test cases
- **Project Tests**: 12+ test cases
- **Task Tests**: 15+ test cases
- **Workspace Tests**: 2+ test cases
- **Edge Cases**: Empty, null, very long strings, special characters

## How to Run

### Quick Start

1. **Setup Environment:**
   ```bash
   cp env.template .env
   # Edit .env and add API keys
   ```

2. **Using Docker:**
   ```bash
   docker-compose up --build
   docker-compose exec backend alembic upgrade head
   ```

3. **Manual Setup:**
   - See [SETUP.md](./SETUP.md) for detailed instructions

### Access Points

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/api/docs

### Running Tests

**Frontend:**
```bash
cd frontend
npm run test:visual    # Visual regression tests
npm run test:css       # CSS assertion tests
```

**Backend:**
```bash
cd backend
pytest tests/ -v       # All API tests
```

## Agent System

The agent can automatically analyze and clone web applications:

```bash
cd agent
python main.py --target asana --pages home projects tasks --mode full
```

See [AGENT_USAGE.md](./AGENT_USAGE.md) for detailed usage.

## Evaluation Criteria Compliance

✅ **Not landing pages**: Focuses on main application (Home/Projects/Tasks)  
✅ **Frontend**: React/Next.js + Tailwind with pixel-perfect replication  
✅ **Visual Testing**: Playwright with dynamic content masking  
✅ **CSS Assertions**: Explicit property value checks  
✅ **Backend**: FastAPI with comprehensive API  
✅ **OpenAPI Specs**: Complete api.yml  
✅ **Database Schema**: schema.sql with migrations  
✅ **Exhaustive Tests**: Edge cases, validation, error handling  
✅ **Docker Setup**: Complete dockerization  
✅ **Clear Documentation**: README, SETUP, and usage guides  

## Technologies Used

- **Frontend**: React, Next.js 14, TypeScript, Tailwind CSS
- **Backend**: FastAPI, SQLAlchemy, PostgreSQL, Alembic
- **Testing**: Playwright, Pytest, Pixelmatch
- **Agent**: Python, Playwright, OpenAI/Anthropic APIs
- **DevOps**: Docker, Docker Compose

## Notes

- Mock data is used in the frontend for UI-only replication
- The agent system can generate code automatically but also includes manual implementations
- All code follows best practices and production-ready patterns
- Comprehensive error handling and validation throughout

## Future Enhancements

- Real-time API integration
- Authentication and authorization
- Enhanced agent capabilities
- Performance optimizations
- Additional test coverage


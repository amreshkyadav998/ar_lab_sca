"""Backend code generator"""

import json
from pathlib import Path
from typing import Dict

from utils.logger import setup_logger
from utils.llm_client import get_llm_client
from utils.config import Config

logger = setup_logger(__name__)


class BackendGenerator:
    """Generates FastAPI backend code"""
    
    def __init__(self, config: Config):
        self.config = config
        self.llm_client = get_llm_client(
            provider=config.llm_provider,
            api_key=config.openai_api_key if config.llm_provider == "openai" else config.anthropic_api_key
        )
        # Get absolute path to backend directory
        agent_dir = Path(__file__).parent.parent
        project_root = agent_dir.parent
        self.backend_dir = project_root / "backend"
        
    async def generate(self, analysis_result: Dict) -> Dict:
        """Generate backend code"""
        logger.info("Generating backend code...")
        
        # Create backend directory structure
        self._setup_directories()
        
        # Generate API routes
        await self._generate_api_routes(analysis_result)
        
        # Generate database schema
        await self._generate_schema(analysis_result)
        
        # Generate models
        await self._generate_models(analysis_result)
        
        # Generate OpenAPI spec
        await self._generate_openapi_spec(analysis_result)
        
        # Generate test cases
        await self._generate_tests(analysis_result)
        
        # Generate main FastAPI app
        await self._generate_main_app()
        
        # Generate requirements.txt
        await self._generate_requirements()
        
        # Generate Dockerfile
        await self._generate_dockerfile()
        
        logger.info("Backend code generation completed")
        return {'status': 'success'}
    
    def _setup_directories(self):
        """Setup backend directory structure"""
        directories = [
            self.backend_dir / "app" / "api" / "v1",
            self.backend_dir / "app" / "models",
            self.backend_dir / "app" / "schemas",
            self.backend_dir / "app" / "crud",
            self.backend_dir / "app" / "db",
            self.backend_dir / "tests",
            self.backend_dir / "alembic" / "versions",
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
    
    async def _generate_api_routes(self, analysis_result: Dict):
        """Generate API route handlers"""
        logger.info("Generating API routes...")
        
        # Extract API endpoints from analysis
        api_endpoints = []
        for page_name, page_data in analysis_result.items():
            if page_name == 'overall':
                continue
            
            api_analysis = page_data.get('api_analysis', {})
            endpoints = api_analysis.get('endpoints', {})
            api_endpoints.extend(endpoints.values())
        
        # Generate routes using LLM
        prompt = f"""
        Generate FastAPI route handlers for these Asana API endpoints:
        
        {json.dumps(api_endpoints, indent=2)}
        
        Requirements:
        1. Use FastAPI with proper type hints
        2. Include request/response schemas using Pydantic
        3. Implement proper validation
        4. Include error handling
        5. Follow REST conventions
        6. Use dependency injection for database sessions
        
        Generate complete route handler code.
        """
        
        routes_code = await self.llm_client.generate(
            prompt=prompt,
            system_prompt="You are an expert FastAPI developer. Generate production-ready API routes with proper schemas and validation."
        )
        
        # Save routes
        routes_path = self.backend_dir / "app" / "api" / "v1" / "routes.py"
        routes_path.write_text(routes_code)
    
    async def _generate_schema(self, analysis_result: Dict):
        """Generate database schema"""
        logger.info("Generating database schema...")
        
        prompt = f"""
        Generate a PostgreSQL database schema for Asana based on this analysis:
        
        {json.dumps(analysis_result, indent=2)}
        
        Requirements:
        1. Create tables for: users, projects, tasks, teams, workspaces
        2. Include proper foreign keys and relationships
        3. Add indexes for performance
        4. Use appropriate data types
        5. Include timestamps (created_at, updated_at)
        
        Generate SQL schema file (schema.sql) and Alembic migration.
        """
        
        schema_code = await self.llm_client.generate(
            prompt=prompt,
            system_prompt="You are a database expert. Generate well-designed PostgreSQL schemas with proper relationships and constraints."
        )
        
        # Save schema
        schema_path = self.backend_dir / "schema.sql"
        schema_path.write_text(schema_code)
        
        # Also generate Alembic migration
        await self._generate_alembic_migration(schema_code)
    
    async def _generate_alembic_migration(self, schema_sql: str):
        """Generate Alembic migration"""
        migration_template = f"""'''Initial migration

Revision ID: 001_initial
Revises: 
Create Date: 2024-01-01 00:00:00.000000

'''
from alembic import op
import sqlalchemy as sa

# revision identifiers
revision = '001_initial'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # Generated from schema.sql
    pass

def downgrade():
    pass
"""
        migration_path = self.backend_dir / "alembic" / "versions" / "001_initial.py"
        migration_path.write_text(migration_template)
    
    async def _generate_models(self, analysis_result: Dict):
        """Generate SQLAlchemy models"""
        logger.info("Generating database models...")
        
        prompt = f"""
        Generate SQLAlchemy models based on this database schema analysis:
        
        {json.dumps(analysis_result, indent=2)}
        
        Requirements:
        1. Use SQLAlchemy 2.0 syntax
        2. Include proper relationships
        3. Add type hints
        4. Include Base model with common fields
        
        Generate complete model files.
        """
        
        models_code = await self.llm_client.generate(
            prompt=prompt,
            system_prompt="You are an expert SQLAlchemy developer. Generate clean, well-structured models."
        )
        
        models_path = self.backend_dir / "app" / "models" / "models.py"
        models_path.write_text(models_code)
    
    async def _generate_openapi_spec(self, analysis_result: Dict):
        """Generate OpenAPI specification"""
        logger.info("Generating OpenAPI spec...")
        
        prompt = f"""
        Generate a comprehensive OpenAPI 3.0 specification for Asana API based on:
        
        {json.dumps(analysis_result, indent=2)}
        
        Include:
        1. All endpoints with methods
        2. Request/response schemas
        3. Authentication
        4. Error responses
        5. Examples
        
        Generate YAML format OpenAPI spec.
        """
        
        openapi_spec = await self.llm_client.generate(
            prompt=prompt,
            system_prompt="You are an OpenAPI expert. Generate comprehensive, well-documented API specifications."
        )
        
        spec_path = self.backend_dir / "api.yml"
        spec_path.write_text(openapi_spec)
    
    async def _generate_tests(self, analysis_result: Dict):
        """Generate exhaustive test cases"""
        logger.info("Generating test cases...")
        
        # Extract endpoints
        endpoints = []
        for page_name, page_data in analysis_result.items():
            if page_name == 'overall':
                continue
            api_analysis = page_data.get('api_analysis', {})
            endpoints.extend(api_analysis.get('endpoints', {}).values())
        
        prompt = f"""
        Generate exhaustive pytest test cases for these API endpoints:
        
        {json.dumps(endpoints, indent=2)}
        
        For each endpoint, test:
        1. Valid requests
        2. Invalid parameters (empty, null, too long, special characters)
        3. Missing required fields
        4. Authentication/authorization
        5. Edge cases
        6. Error handling
        
        Generate complete pytest test file with fixtures and test functions.
        """
        
        tests_code = await self.llm_client.generate(
            prompt=prompt,
            system_prompt="You are a testing expert. Generate comprehensive test cases covering all edge cases and variations."
        )
        
        tests_path = self.backend_dir / "tests" / "test_api.py"
        tests_path.write_text(tests_code)
    
    async def _generate_main_app(self):
        """Generate main FastAPI application"""
        main_app_code = """from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.routes import api_router
from app.db.database import engine, Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Asana Clone API",
    description="High-fidelity Asana API replica",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")
"""
        main_path = self.backend_dir / "main.py"
        main_path.write_text(main_app_code)
    
    async def _generate_requirements(self):
        """Generate requirements.txt"""
        requirements = """fastapi>=0.109.0
uvicorn[standard]>=0.27.0
sqlalchemy>=2.0.25
alembic>=1.13.0
psycopg2-binary>=2.9.9
pydantic>=2.6.0
pydantic-settings>=2.1.0
python-dotenv>=1.0.0
pytest>=7.4.4
pytest-asyncio>=0.23.3
httpx>=0.26.0
"""
        requirements_path = self.backend_dir / "requirements.txt"
        requirements_path.write_text(requirements)
    
    async def _generate_dockerfile(self):
        """Generate Dockerfile"""
        dockerfile = """FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
        dockerfile_path = self.backend_dir / "Dockerfile"
        dockerfile_path.write_text(dockerfile)


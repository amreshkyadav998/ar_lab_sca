#!/usr/bin/env python3
"""
Clooney - Web App Cloning Agent
Main entry point for the cloning agent system
"""

import argparse
import asyncio
import os
import sys
from pathlib import Path
from typing import List, Optional

from dotenv import load_dotenv

# Add agent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from analyzers.asana_analyzer import AsanaAnalyzer
from generators.frontend_generator import FrontendGenerator
from generators.backend_generator import BackendGenerator
from utils.logger import setup_logger
from utils.config import Config

# Load environment variables
load_dotenv()

logger = setup_logger(__name__)


class ClooneyAgent:
    """Main agent orchestrating the cloning process"""
    
    def __init__(self, config: Config):
        self.config = config
        self.analyzer = None
        self.frontend_generator = None
        self.backend_generator = None
        
    async def analyze(self, target: str, pages: List[str]):
        """Analyze the target web application"""
        logger.info(f"Starting analysis of {target} for pages: {', '.join(pages)}")
        
        if target.lower() == "asana":
            self.analyzer = AsanaAnalyzer(config=self.config)
        else:
            raise ValueError(f"Unsupported target: {target}")
        
        analysis_result = await self.analyzer.analyze(pages=pages)
        logger.info("Analysis completed successfully")
        return analysis_result
    
    async def generate_frontend(self, analysis_result: dict):
        """Generate frontend code from analysis"""
        logger.info("Generating frontend code...")
        self.frontend_generator = FrontendGenerator(config=self.config)
        result = await self.frontend_generator.generate(analysis_result)
        logger.info("Frontend generation completed")
        return result
    
    async def generate_backend(self, analysis_result: dict):
        """Generate backend code from analysis"""
        logger.info("Generating backend code...")
        self.backend_generator = BackendGenerator(config=self.config)
        result = await self.backend_generator.generate(analysis_result)
        logger.info("Backend generation completed")
        return result
    
    async def run(self, target: str, pages: List[str], mode: str = "full"):
        """Run the complete cloning process"""
        logger.info("=" * 60)
        logger.info("CLOONEY - Web App Cloning Agent")
        logger.info("=" * 60)
        
        try:
            # Step 1: Analyze
            analysis_result = await self.analyze(target, pages)
            
            # Step 2: Generate based on mode
            if mode in ["full", "frontend"]:
                await self.generate_frontend(analysis_result)
            
            if mode in ["full", "backend"]:
                await self.generate_backend(analysis_result)
            
            logger.info("=" * 60)
            logger.info("Cloning process completed successfully!")
            logger.info("=" * 60)
            
        except Exception as e:
            logger.error(f"Error during cloning process: {e}", exc_info=True)
            sys.exit(1)


async def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Clooney - Web App Cloning Agent"
    )
    parser.add_argument(
        "--target",
        type=str,
        required=True,
        help="Target web application to clone (e.g., asana)"
    )
    parser.add_argument(
        "--pages",
        nargs="+",
        required=True,
        help="Pages to clone (e.g., home projects tasks)"
    )
    parser.add_argument(
        "--mode",
        type=str,
        choices=["full", "frontend", "backend"],
        default="full",
        help="Cloning mode: full, frontend, or backend"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="./output",
        help="Output directory for generated code"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    # Create config
    config = Config(
        output_dir=Path(args.output_dir),
        verbose=args.verbose,
        llm_provider=os.getenv("LLM_PROVIDER", "openai"),
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
    )
    
    # Create and run agent
    agent = ClooneyAgent(config=config)
    await agent.run(
        target=args.target,
        pages=args.pages,
        mode=args.mode
    )


if __name__ == "__main__":
    asyncio.run(main())


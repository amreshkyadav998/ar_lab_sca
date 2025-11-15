"""Asana-specific analyzer"""

import asyncio
from typing import Dict, List, Optional
from pathlib import Path

from utils.logger import setup_logger
from utils.scraper import WebScraper
from utils.llm_client import get_llm_client
from utils.config import Config

logger = setup_logger(__name__)


class AsanaAnalyzer:
    """Analyzer for Asana web application"""
    
    BASE_URL = "https://app.asana.com"
    
    def __init__(self, config: Config):
        self.config = config
        self.llm_client = get_llm_client(
            provider=config.llm_provider,
            api_key=config.openai_api_key if config.llm_provider == "openai" else config.anthropic_api_key
        )
        self.results = {}
    
    async def analyze(self, pages: List[str]) -> Dict:
        """Analyze Asana pages"""
        logger.info(f"Analyzing Asana pages: {', '.join(pages)}")
        
        async with WebScraper(headless=True) as scraper:
            for page in pages:
                logger.info(f"Analyzing {page} page...")
                page_result = await self._analyze_page(scraper, page)
                self.results[page] = page_result
        
        # Analyze overall structure and patterns
        overall_analysis = await self._analyze_overall()
        self.results['overall'] = overall_analysis
        
        return self.results
    
    async def _analyze_page(self, scraper: WebScraper, page: str) -> Dict:
        """Analyze a specific page"""
        # Map page names to URLs
        url_map = {
            'home': f"{self.BASE_URL}/",
            'projects': f"{self.BASE_URL}/projects",
            'tasks': f"{self.BASE_URL}/tasks"
        }
        
        url = url_map.get(page.lower())
        if not url:
            logger.warning(f"Unknown page: {page}. Skipping...")
            return {}
        
        # Scrape the page
        scraped_data = await scraper.scrape_page(url)
        
        # Use LLM to analyze the structure
        analysis_prompt = f"""
        Analyze this web page from Asana ({page} page) and provide:
        
        1. UI Components: List all major UI components (buttons, cards, lists, forms, etc.)
        2. Layout Structure: Describe the layout and grid system
        3. Color Scheme: Extract color codes and usage patterns
        4. Typography: Font families, sizes, weights
        5. Spacing: Padding and margin patterns
        6. Interactions: User interaction patterns (hover, click, etc.)
        7. Data Structure: What data is displayed and how it's structured
        
        HTML snippet:
        {scraped_data['html'][:5000]}  # First 5000 chars
        
        CSS computed styles:
        {scraped_data['computed_styles']}
        
        Provide a structured JSON response.
        """
        
        analysis = await self.llm_client.generate(
            prompt=analysis_prompt,
            system_prompt="You are an expert web developer analyzing web applications. Provide detailed, structured analysis in JSON format."
        )
        
        # Extract API information
        api_analysis = await self._analyze_apis(scraped_data.get('api_calls', []))
        
        return {
            'url': url,
            'scraped_data': {
                'stylesheets': scraped_data['stylesheets'],
                'scripts': scraped_data['scripts'],
                'computed_styles': scraped_data['computed_styles']
            },
            'ui_analysis': analysis,
            'api_analysis': api_analysis,
            'screenshot': scraped_data['screenshot']
        }
    
    async def _analyze_apis(self, api_calls: List[Dict]) -> Dict:
        """Analyze API calls made by the page"""
        if not api_calls:
            return {}
        
        # Group by endpoint
        endpoints = {}
        for call in api_calls:
            url = call['url']
            method = call['method']
            key = f"{method} {url}"
            
            if key not in endpoints:
                endpoints[key] = {
                    'method': method,
                    'url': url,
                    'headers': call.get('headers', {}),
                    'count': 0
                }
            endpoints[key]['count'] += 1
        
        # Use LLM to infer API structure
        api_prompt = f"""
        Analyze these API endpoints from Asana and provide:
        
        1. Endpoint patterns and REST structure
        2. Request parameters (query, body, headers)
        3. Likely response structure based on endpoint naming
        4. Authentication method
        
        Endpoints:
        {endpoints}
        
        Provide structured analysis in JSON format.
        """
        
        api_analysis = await self.llm_client.generate(
            prompt=api_prompt,
            system_prompt="You are an API expert. Analyze endpoints and infer their structure and purpose."
        )
        
        return {
            'endpoints': endpoints,
            'analysis': api_analysis
        }
    
    async def _analyze_overall(self) -> Dict:
        """Analyze overall patterns across pages"""
        overall_prompt = f"""
        Analyze the overall architecture and patterns across these Asana pages:
        
        {list(self.results.keys())}
        
        Provide:
        1. Common UI patterns
        2. Design system components
        3. Navigation structure
        4. Data flow patterns
        5. State management approach
        
        Provide structured JSON response.
        """
        
        analysis = await self.llm_client.generate(
            prompt=overall_prompt,
            system_prompt="You are an expert architect analyzing web application patterns."
        )
        
        return {'analysis': analysis}


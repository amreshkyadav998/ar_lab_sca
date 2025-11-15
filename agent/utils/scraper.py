"""Web scraping utilities"""

import asyncio
from typing import Dict, List, Optional
from urllib.parse import urljoin, urlparse

import aiohttp
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright, Browser, Page


class WebScraper:
    """Web scraper using Playwright for dynamic content"""
    
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.browser: Optional[Browser] = None
    
    async def __aenter__(self):
        """Async context manager entry"""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=self.headless)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.browser:
            await self.browser.close()
        await self.playwright.stop()
    
    async def scrape_page(
        self,
        url: str,
        wait_selector: Optional[str] = None,
        wait_timeout: int = 30000
    ) -> Dict:
        """Scrape a single page"""
        if not self.browser:
            raise RuntimeError("Scraper not initialized. Use async context manager.")
        
        context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )
        page = await context.new_page()
        
        try:
            await page.goto(url, wait_until='networkidle', timeout=wait_timeout)
            
            if wait_selector:
                await page.wait_for_selector(wait_selector, timeout=wait_timeout)
            
            # Get page content
            html = await page.content()
            soup = BeautifulSoup(html, 'lxml')
            
            # Extract stylesheets
            stylesheets = []
            for link in soup.find_all('link', rel='stylesheet'):
                href = link.get('href')
                if href:
                    stylesheets.append(urljoin(url, href))
            
            # Extract scripts
            scripts = []
            for script in soup.find_all('script', src=True):
                scripts.append(urljoin(url, script['src']))
            
            # Get computed styles for key elements
            computed_styles = await self._extract_computed_styles(page)
            
            # Get screenshot
            screenshot = await page.screenshot(full_page=True)
            
            # Extract API calls made by the page
            api_calls = await self._capture_api_calls(page)
            
            return {
                'url': url,
                'html': html,
                'soup': soup,
                'stylesheets': stylesheets,
                'scripts': scripts,
                'computed_styles': computed_styles,
                'screenshot': screenshot,
                'api_calls': api_calls
            }
            
        finally:
            await context.close()
    
    async def _extract_computed_styles(self, page: Page) -> Dict:
        """Extract computed styles for key UI elements"""
        # This will be enhanced to extract specific element styles
        styles = {}
        
        # Example: extract styles for buttons, inputs, cards, etc.
        selectors = [
            'button',
            'input',
            '.card',
            '.task',
            '.project',
            '[class*="task"]',
            '[class*="project"]'
        ]
        
        for selector in selectors:
            try:
                elements = await page.query_selector_all(selector)
                for i, element in enumerate(elements[:10]):  # Limit to first 10
                    computed = await element.evaluate("""
                        (el) => {
                            const styles = window.getComputedStyle(el);
                            return {
                                color: styles.color,
                                backgroundColor: styles.backgroundColor,
                                fontSize: styles.fontSize,
                                fontWeight: styles.fontWeight,
                                padding: styles.padding,
                                margin: styles.margin,
                                border: styles.border,
                                borderRadius: styles.borderRadius,
                                width: styles.width,
                                height: styles.height
                            };
                        }
                    """)
                    styles[f"{selector}_{i}"] = computed
            except Exception as e:
                continue
        
        return styles
    
    async def _capture_api_calls(self, page: Page) -> List[Dict]:
        """Capture API calls made by the page"""
        api_calls = []
        
        def handle_request(request):
            if request.resource_type in ['xhr', 'fetch', 'websocket']:
                api_calls.append({
                    'url': request.url,
                    'method': request.method,
                    'headers': request.headers,
                    'post_data': request.post_data
                })
        
        page.on('request', handle_request)
        
        # Wait a bit for requests to be made
        await asyncio.sleep(2)
        
        return api_calls


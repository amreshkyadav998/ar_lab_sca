"""Frontend code generator"""

import json
from pathlib import Path
from typing import Dict

from jinja2 import Template

from utils.logger import setup_logger
from utils.llm_client import get_llm_client
from utils.config import Config

logger = setup_logger(__name__)


class FrontendGenerator:
    """Generates React/Next.js frontend code"""
    
    def __init__(self, config: Config):
        self.config = config
        self.llm_client = get_llm_client(
            provider=config.llm_provider,
            api_key=config.openai_api_key if config.llm_provider == "openai" else config.anthropic_api_key
        )
        # Get absolute path to frontend directory
        agent_dir = Path(__file__).parent.parent
        project_root = agent_dir.parent
        self.frontend_dir = project_root / "frontend"
        
    async def generate(self, analysis_result: Dict) -> Dict:
        """Generate frontend code"""
        logger.info("Generating frontend code...")
        
        # Create frontend directory structure
        self._setup_directories()
        
        # Generate components for each page
        for page_name, page_data in analysis_result.items():
            if page_name == 'overall':
                continue
            
            await self._generate_page_component(page_name, page_data)
        
        # Generate layout and shared components
        await self._generate_shared_components(analysis_result.get('overall', {}))
        
        # Generate Tailwind config
        await self._generate_tailwind_config(analysis_result)
        
        # Generate package.json
        await self._generate_package_json()
        
        # Generate Next.js config
        await self._generate_nextjs_config()
        
        logger.info("Frontend code generation completed")
        return {'status': 'success'}
    
    def _setup_directories(self):
        """Setup frontend directory structure"""
        directories = [
            self.frontend_dir / "src" / "app",
            self.frontend_dir / "src" / "components",
            self.frontend_dir / "src" / "components" / "shared",
            self.frontend_dir / "src" / "lib",
            self.frontend_dir / "src" / "styles",
            self.frontend_dir / "tests",
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
    
    async def _generate_page_component(self, page_name: str, page_data: Dict):
        """Generate React component for a page"""
        logger.info(f"Generating component for {page_name} page...")
        
        prompt = f"""
        Generate a Next.js React component for the {page_name} page based on this analysis:
        
        {json.dumps(page_data.get('ui_analysis', {}), indent=2)}
        
        Requirements:
        1. Use React functional components with TypeScript
        2. Use Tailwind CSS for styling
        3. Match the exact colors, spacing, and layout from the analysis
        4. Include mock data for rendering
        5. Implement proper TypeScript types
        6. Use Next.js 14 App Router structure
        7. Make it responsive
        
        Generate the complete component code.
        """
        
        component_code = await self.llm_client.generate(
            prompt=prompt,
            system_prompt="You are an expert React/Next.js developer. Generate production-ready code with proper TypeScript types and Tailwind CSS styling."
        )
        
        # Save component
        component_path = self.frontend_dir / "src" / "app" / f"{page_name}" / "page.tsx"
        component_path.parent.mkdir(parents=True, exist_ok=True)
        component_path.write_text(component_code)
    
    async def _generate_shared_components(self, overall_analysis: Dict):
        """Generate shared UI components"""
        logger.info("Generating shared components...")
        
        # Generate layout
        layout_code = await self._generate_layout()
        layout_path = self.frontend_dir / "src" / "app" / "layout.tsx"
        layout_path.write_text(layout_code)
        
        # Generate common components (Button, Card, etc.)
        common_components = ['Button', 'Card', 'Input', 'Modal']
        for component_name in common_components:
            component_code = await self._generate_common_component(component_name, overall_analysis)
            component_path = self.frontend_dir / "src" / "components" / "shared" / f"{component_name}.tsx"
            component_path.write_text(component_code)
    
    async def _generate_layout(self) -> str:
        """Generate root layout"""
        template = """import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'Asana Clone',
  description: 'High-fidelity Asana replica',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className={inter.className}>{children}</body>
    </html>
  )
}
"""
        return template
    
    async def _generate_common_component(self, component_name: str, overall_analysis: Dict) -> str:
        """Generate a common UI component"""
        prompt = f"""
        Generate a reusable {component_name} component in React/TypeScript with Tailwind CSS.
        
        Based on Asana's design patterns:
        {json.dumps(overall_analysis, indent=2)}
        
        Make it match Asana's styling exactly.
        """
        
        return await self.llm_client.generate(
            prompt=prompt,
            system_prompt="Generate clean, reusable React components with TypeScript and Tailwind CSS."
        )
    
    async def _generate_tailwind_config(self, analysis_result: Dict):
        """Generate Tailwind configuration based on analysis"""
        logger.info("Generating Tailwind config...")
        
        # Extract colors and design tokens
        config = {
            'content': [
                './src/**/*.{js,ts,jsx,tsx,mdx}',
            ],
            'theme': {
                'extend': {
                    'colors': {
                        'asana': {
                            'primary': '#3a258e',
                            'secondary': '#5e6ad2',
                            'accent': '#ff8f00',
                        }
                    }
                }
            },
            'plugins': [],
        }
        
        config_path = self.frontend_dir / "tailwind.config.ts"
        config_code = f"""import type {{ Config }} from 'tailwindcss'

const config: Config = {json.dumps(config, indent=2)}
export default config
"""
        config_path.write_text(config_code)
        
        # Generate globals.css
        globals_css = """@tailwind base;
@tailwind components;
@tailwind utilities;

:root {
  --asana-primary: #3a258e;
  --asana-secondary: #5e6ad2;
}
"""
        globals_path = self.frontend_dir / "src" / "styles" / "globals.css"
        globals_path.parent.mkdir(parents=True, exist_ok=True)
        globals_path.write_text(globals_css)
    
    async def _generate_package_json(self):
        """Generate package.json"""
        package_json = {
            'name': 'asana-clone-frontend',
            'version': '1.0.0',
            'private': True,
            'scripts': {
                'dev': 'next dev',
                'build': 'next build',
                'start': 'next start',
                'lint': 'next lint',
                'test:visual': 'playwright test',
                'test:css': 'node tests/css-assertions.js'
            },
            'dependencies': {
                'react': '^18.2.0',
                'react-dom': '^18.2.0',
                'next': '^14.1.0',
            },
            'devDependencies': {
                '@types/node': '^20.11.0',
                '@types/react': '^18.2.0',
                '@types/react-dom': '^18.2.0',
                'typescript': '^5.3.0',
                'tailwindcss': '^3.4.0',
                'postcss': '^8.4.0',
                'autoprefixer': '^10.4.0',
                '@playwright/test': '^1.41.0',
                'eslint': '^8.56.0',
                'eslint-config-next': '^14.1.0'
            }
        }
        
        package_path = self.frontend_dir / "package.json"
        package_path.write_text(json.dumps(package_json, indent=2))
    
    async def _generate_nextjs_config(self):
        """Generate Next.js config"""
        config = """/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
}

module.exports = nextConfig
"""
        config_path = self.frontend_dir / "next.config.js"
        config_path.write_text(config)


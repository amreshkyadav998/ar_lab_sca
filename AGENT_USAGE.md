# Agent Usage Guide

This guide explains how to use the Clooney web app cloning agent.

## Overview

The Clooney agent is an intelligent system that can analyze and replicate web applications. It focuses on:
- Analyzing target web applications (e.g., Asana)
- Generating pixel-perfect frontend code (React/Next.js + Tailwind)
- Generating backend APIs (FastAPI + PostgreSQL)
- Creating comprehensive test suites

## Prerequisites

Before running the agent, ensure you have:

1. **API Key**: OpenAI or Anthropic API key
2. **Python 3.10+**: Installed and working
3. **Environment Setup**: `.env` file configured

## Setup

1. **Configure Environment:**

```bash
cp env.template .env
# Edit .env and add your API key:
# OPENAI_API_KEY=your_key_here
# or
# ANTHROPIC_API_KEY=your_key_here
# LLM_PROVIDER=openai  # or anthropic
```

2. **Install Dependencies:**

```bash
cd agent
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. **Install Playwright (for scraping):**

```bash
playwright install chromium
```

## Basic Usage

### Full Replication (Frontend + Backend)

```bash
python main.py --target asana --pages home projects tasks --mode full
```

### Frontend Only

```bash
python main.py --target asana --pages home projects tasks --mode frontend
```

### Backend Only

```bash
python main.py --target asana --pages home projects tasks --mode backend
```

## Command Line Arguments

```
--target TARGET        Target web application (e.g., asana)
--pages PAGES [PAGES ...]   Pages to clone (e.g., home projects tasks)
--mode {full,frontend,backend}  Cloning mode (default: full)
--output-dir OUTPUT_DIR  Output directory (default: ./output)
--verbose               Enable verbose logging
```

## How It Works

### Analysis Phase

1. **Web Scraping**: The agent uses Playwright to:
   - Load target pages
   - Extract HTML structure
   - Capture CSS computed styles
   - Record API calls made by the page
   - Take screenshots for reference

2. **API Inspection**: 
   - Intercepts network requests
   - Analyzes request/response patterns
   - Infers API structure

3. **LLM Analysis**:
   - Uses GPT-4 or Claude to:
     - Analyze page structure
     - Extract UI patterns
     - Infer business logic
     - Generate structured analysis

### Generation Phase

1. **Frontend Generation**:
   - Creates React/Next.js components
   - Generates Tailwind CSS configurations
   - Matches exact colors and styles
   - Implements responsive layouts

2. **Backend Generation**:
   - Creates FastAPI routes
   - Generates Pydantic schemas
   - Creates database models
   - Generates migrations
   - Creates OpenAPI specs

3. **Testing**:
   - Generates test cases
   - Creates visual test suites
   - Generates CSS assertion tests

## Output Structure

```
output/
├── frontend/          # Generated React/Next.js code
│   ├── src/
│   └── package.json
├── backend/           # Generated FastAPI code
│   ├── app/
│   └── main.py
├── analysis/          # Analysis results
│   ├── home.json
│   ├── projects.json
│   └── tasks.json
└── screenshots/       # Reference screenshots
    ├── home.png
    ├── projects.png
    └── tasks.png
```

## Examples

### Example 1: Clone Asana Home Page

```bash
python main.py --target asana --pages home --mode frontend
```

### Example 2: Clone Multiple Pages

```bash
python main.py --target asana --pages home projects tasks --mode full --verbose
```

### Example 3: Custom Output Directory

```bash
python main.py --target asana --pages home --mode full --output-dir ./my-clone
```

## Tips for Best Results

1. **Use Verbose Mode**: Enable `--verbose` to see detailed progress
2. **Start Small**: Begin with a single page before cloning multiple
3. **Review Analysis**: Check the analysis JSON files before generation
4. **Iterate**: Run the agent multiple times with different pages
5. **API Keys**: Ensure your API key has sufficient quota

## Troubleshooting

### Issue: "OpenAI API key is required"

**Solution**: Add your API key to `.env`:
```bash
OPENAI_API_KEY=your_key_here
```

### Issue: Playwright not found

**Solution**: Install Playwright:
```bash
playwright install chromium
```

### Issue: Rate limit errors

**Solution**: 
- Use a different LLM provider
- Reduce the number of pages analyzed at once
- Add delays between requests

### Issue: Scraping fails

**Solution**:
- Check internet connection
- Verify target URL is accessible
- Some sites may require authentication (not supported yet)

## Limitations

1. **Authentication**: Cannot scrape authenticated pages
2. **Dynamic Content**: Some JavaScript-heavy content may not be fully captured
3. **Rate Limits**: API rate limits may affect large-scale cloning
4. **Complex Interactions**: Some complex UI interactions may require manual adjustment

## Advanced Usage

### Custom Analyzers

You can extend the agent by creating custom analyzers in `agent/analyzers/`.

### Custom Generators

Create custom generators in `agent/generators/` for specialized code generation.

### Integration with Existing Projects

The generated code can be integrated into existing projects. Review the output and adapt as needed.

## Next Steps

After running the agent:

1. **Review Generated Code**: Check the output directory
2. **Run Tests**: Execute generated test suites
3. **Manual Adjustments**: Make any necessary tweaks
4. **Deploy**: Deploy your cloned application

For more information, see [SETUP.md](./SETUP.md) and [README.md](./README.md).


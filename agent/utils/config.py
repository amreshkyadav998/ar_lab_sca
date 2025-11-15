"""Configuration management for the agent"""

from pathlib import Path
from typing import Optional


class Config:
    """Agent configuration"""
    
    def __init__(
        self,
        output_dir: Path,
        verbose: bool = False,
        llm_provider: str = "openai",
        openai_api_key: Optional[str] = None,
        anthropic_api_key: Optional[str] = None,
        max_iterations: int = 10,
    ):
        self.output_dir = Path(output_dir)
        self.verbose = verbose
        self.llm_provider = llm_provider
        self.openai_api_key = openai_api_key
        self.anthropic_api_key = anthropic_api_key
        self.max_iterations = max_iterations
        
        # Create output directory
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def validate(self):
        """Validate configuration"""
        if self.llm_provider == "openai" and not self.openai_api_key:
            raise ValueError("OpenAI API key is required")
        if self.llm_provider == "anthropic" and not self.anthropic_api_key:
            raise ValueError("Anthropic API key is required")


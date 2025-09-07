import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application configuration settings loaded from environment variables."""
    
    # OpenAI Configuration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    MODEL_NAME: str = os.getenv("MODEL_NAME", "gpt-5")
    
    # Screenshot Configuration
    DEFAULT_VIEWPORT_WIDTH: int = int(os.getenv("DEFAULT_VIEWPORT_WIDTH", "1280"))
    DEFAULT_VIEWPORT_HEIGHT: int = int(os.getenv("DEFAULT_VIEWPORT_HEIGHT", "800"))
    DEFAULT_WAIT_UNTIL: str = os.getenv("DEFAULT_WAIT_UNTIL", "networkidle")
    SCREENSHOT_TIMEOUT: int = int(os.getenv("SCREENSHOT_TIMEOUT", "30000"))
    
    # Agent Configuration
    MAX_TURNS: int = int(os.getenv("MAX_TURNS", "3"))
    VERBOSITY: str = os.getenv("VERBOSITY", "low")
    REASONING_EFFORT: str = os.getenv("REASONING_EFFORT", "minimal")
    
    @classmethod
    def validate(cls) -> None:
        """Validate required configuration settings."""
        if not cls.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY is required. Please set it in your .env file or environment variables."
            )
    
    @classmethod
    def get_screenshot_defaults(cls) -> dict:
        """Get default screenshot configuration."""
        return {
            "viewport_width": cls.DEFAULT_VIEWPORT_WIDTH,
            "viewport_height": cls.DEFAULT_VIEWPORT_HEIGHT,
            "wait_until": cls.DEFAULT_WAIT_UNTIL,
            "timeout": cls.SCREENSHOT_TIMEOUT
        }

settings = Settings()
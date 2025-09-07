import os
import pytest
from unittest.mock import patch

from src.config.settings import Settings

class TestSettings:
    """Test cases for configuration settings."""
    
    def test_default_settings(self):
        """Test default configuration values."""
        # Create a fresh settings instance
        settings = Settings()
        
        assert settings.MODEL_NAME == "gpt-5"
        assert settings.DEFAULT_VIEWPORT_WIDTH == 1280
        assert settings.DEFAULT_VIEWPORT_HEIGHT == 800
        assert settings.DEFAULT_WAIT_UNTIL == "networkidle"
        assert settings.SCREENSHOT_TIMEOUT == 30000
        assert settings.MAX_TURNS == 3
        assert settings.VERBOSITY == "low"
        assert settings.REASONING_EFFORT == "minimal"
    
    @patch.dict(os.environ, {
        'OPENAI_API_KEY': 'test-key-123',
        'MODEL_NAME': 'gpt-4',
        'DEFAULT_VIEWPORT_WIDTH': '1920',
        'DEFAULT_VIEWPORT_HEIGHT': '1080',
        'MAX_TURNS': '5'
    })
    def test_environment_override(self):
        """Test that environment variables override defaults."""
        settings = Settings()
        
        assert settings.OPENAI_API_KEY == "test-key-123"
        assert settings.MODEL_NAME == "gpt-4"
        assert settings.DEFAULT_VIEWPORT_WIDTH == 1920
        assert settings.DEFAULT_VIEWPORT_HEIGHT == 1080
        assert settings.MAX_TURNS == 5
    
    @patch.dict(os.environ, {'OPENAI_API_KEY': 'valid-key'})
    def test_validate_success(self):
        """Test successful validation with API key."""
        settings = Settings()
        # Should not raise an exception
        settings.validate()
    
    @patch.dict(os.environ, {}, clear=True)
    def test_validate_missing_api_key(self):
        """Test validation failure with missing API key."""
        settings = Settings()
        
        with pytest.raises(ValueError) as exc_info:
            settings.validate()
        
        assert "OPENAI_API_KEY is required" in str(exc_info.value)
    
    def test_get_screenshot_defaults(self):
        """Test screenshot defaults retrieval."""
        settings = Settings()
        defaults = settings.get_screenshot_defaults()
        
        expected = {
            "viewport_width": settings.DEFAULT_VIEWPORT_WIDTH,
            "viewport_height": settings.DEFAULT_VIEWPORT_HEIGHT,
            "wait_until": settings.DEFAULT_WAIT_UNTIL,
            "timeout": settings.SCREENSHOT_TIMEOUT
        }
        
        assert defaults == expected
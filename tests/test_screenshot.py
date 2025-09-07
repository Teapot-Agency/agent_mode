import pytest
import tempfile
import os
from pathlib import Path
from unittest.mock import patch, AsyncMock

from src.tools.screenshot import ScreenshotTool, capture_screenshot_sync

class TestScreenshotTool:
    """Test cases for the screenshot tool."""
    
    @pytest.mark.asyncio
    async def test_capture_screenshot_success(self):
        """Test successful screenshot capture."""
        with patch('src.tools.screenshot.async_playwright') as mock_playwright:
            # Mock playwright components
            mock_browser = AsyncMock()
            mock_context = AsyncMock()
            mock_page = AsyncMock()
            
            mock_playwright.return_value.__aenter__.return_value.chromium.launch.return_value = mock_browser
            mock_browser.new_context.return_value = mock_context
            mock_context.new_page.return_value = mock_page
            
            # Mock screenshot method to create a temporary file
            def mock_screenshot(*args, **kwargs):
                # Create a temporary file at the specified path
                path = kwargs.get('path')
                if path:
                    Path(path).touch()
            
            mock_page.screenshot.side_effect = mock_screenshot
            
            # Execute test
            result = await ScreenshotTool.capture_screenshot("https://example.com")
            
            # Verify results
            assert result is not None
            assert result.endswith('.png')
            assert Path(result).exists()
            
            # Verify method calls
            mock_page.goto.assert_called_once()
            mock_page.screenshot.assert_called_once()
            mock_browser.close.assert_called_once()
            
            # Cleanup
            if Path(result).exists():
                Path(result).unlink()
    
    def test_capture_screenshot_sync(self):
        """Test synchronous wrapper function."""
        with patch('src.tools.screenshot.asyncio.run') as mock_run:
            mock_run.return_value = "/path/to/screenshot.png"
            
            result = capture_screenshot_sync("https://example.com")
            
            assert result == "/path/to/screenshot.png"
            mock_run.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_capture_screenshot_with_options(self):
        """Test screenshot capture with custom options."""
        with patch('src.tools.screenshot.async_playwright') as mock_playwright:
            mock_browser = AsyncMock()
            mock_context = AsyncMock()
            mock_page = AsyncMock()
            
            mock_playwright.return_value.__aenter__.return_value.chromium.launch.return_value = mock_browser
            mock_browser.new_context.return_value = mock_context
            mock_context.new_page.return_value = mock_page
            mock_page.screenshot.return_value = None
            
            # Execute with custom options
            await ScreenshotTool.capture_screenshot(
                url="https://example.com",
                full_page=False,
                viewport_width=1920,
                viewport_height=1080,
                wait_until="load",
                wait_for_selector=".main-content",
                consent_click_selector="#cookie-accept"
            )
            
            # Verify browser context was created with correct viewport
            mock_browser.new_context.assert_called_once_with(
                viewport={"width": 1920, "height": 1080}
            )
            
            # Verify page navigation
            mock_page.goto.assert_called_once_with(
                "https://example.com",
                wait_until="load",
                timeout=30000  # From settings
            )
            
            # Verify consent button click
            mock_page.click.assert_called_once_with("#cookie-accept", timeout=5000)
            
            # Verify selector wait
            mock_page.wait_for_selector.assert_called_once_with(".main-content", timeout=10000)
    
    @pytest.mark.asyncio
    async def test_capture_screenshot_failure(self):
        """Test screenshot capture failure handling."""
        with patch('src.tools.screenshot.async_playwright') as mock_playwright:
            # Mock playwright to raise an exception
            mock_playwright.return_value.__aenter__.return_value.chromium.launch.side_effect = Exception("Browser launch failed")
            
            # Execute and expect exception
            with pytest.raises(Exception) as exc_info:
                await ScreenshotTool.capture_screenshot("https://example.com")
            
            assert "Screenshot capture failed" in str(exc_info.value)
            assert "Browser launch failed" in str(exc_info.value)
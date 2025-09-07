import asyncio
import tempfile
from pathlib import Path
from typing import Optional, Literal
from playwright.async_api import async_playwright
from src.config.settings import settings

class ScreenshotTool:
    """Tool for capturing website screenshots using Playwright."""
    
    @staticmethod
    async def capture_screenshot(
        url: str,
        full_page: bool = True,
        viewport_width: int = settings.DEFAULT_VIEWPORT_WIDTH,
        viewport_height: int = settings.DEFAULT_VIEWPORT_HEIGHT,
        wait_until: Literal["domcontentloaded", "load", "networkidle"] = "networkidle",
        wait_for_selector: Optional[str] = None,
        consent_click_selector: Optional[str] = None
    ) -> str:
        """
        Capture a screenshot of a website.
        
        Args:
            url: The URL to capture
            full_page: Whether to capture the full page or just viewport
            viewport_width: Browser viewport width in pixels
            viewport_height: Browser viewport height in pixels
            wait_until: When to consider navigation finished
            wait_for_selector: Optional CSS selector to wait for before screenshot
            consent_click_selector: Optional CSS selector for cookie consent buttons
            
        Returns:
            Path to the saved screenshot file
            
        Raises:
            Exception: If screenshot capture fails
        """
        async with async_playwright() as p:
            try:
                # Launch browser
                browser = await p.chromium.launch(headless=True)
                context = await browser.new_context(
                    viewport={"width": viewport_width, "height": viewport_height}
                )
                page = await context.new_page()
                
                # Navigate to URL
                await page.goto(
                    url, 
                    wait_until=wait_until,
                    timeout=settings.SCREENSHOT_TIMEOUT
                )
                
                # Handle cookie consent if selector provided
                if consent_click_selector:
                    try:
                        await page.click(consent_click_selector, timeout=5000)
                        await page.wait_for_timeout(2000)  # Wait for consent to process
                    except Exception:
                        # Continue if consent button not found or clickable
                        pass
                
                # Wait for specific selector if provided
                if wait_for_selector:
                    await page.wait_for_selector(
                        wait_for_selector, 
                        timeout=10000
                    )
                
                # Create temporary file for screenshot
                with tempfile.NamedTemporaryFile(
                    suffix=".png", 
                    delete=False
                ) as tmp_file:
                    screenshot_path = tmp_file.name
                
                # Capture screenshot
                await page.screenshot(
                    path=screenshot_path,
                    full_page=full_page,
                    type="png"
                )
                
                await browser.close()
                return screenshot_path
                
            except Exception as e:
                if 'browser' in locals():
                    await browser.close()
                raise Exception(f"Screenshot capture failed: {str(e)}")

def capture_screenshot_sync(
    url: str,
    full_page: bool = True,
    viewport_width: int = settings.DEFAULT_VIEWPORT_WIDTH,
    viewport_height: int = settings.DEFAULT_VIEWPORT_HEIGHT,
    wait_until: Literal["domcontentloaded", "load", "networkidle"] = "networkidle",
    wait_for_selector: Optional[str] = None,
    consent_click_selector: Optional[str] = None
) -> str:
    """
    Synchronous wrapper for the screenshot capture function.
    
    This function is designed to be used as a tool by the OpenAI Agents SDK,
    which requires synchronous functions.
    
    Args:
        url: The URL to capture (required)
        full_page: Whether to capture the full page or just viewport (default: True)
        viewport_width: Browser viewport width in pixels (default: from settings)
        viewport_height: Browser viewport height in pixels (default: from settings)
        wait_until: When to consider navigation finished (default: networkidle)
        wait_for_selector: Optional CSS selector to wait for before screenshot
        consent_click_selector: Optional CSS selector for cookie consent buttons
        
    Returns:
        Path to the saved screenshot file as a string
    """
    return asyncio.run(
        ScreenshotTool.capture_screenshot(
            url=url,
            full_page=full_page,
            viewport_width=viewport_width,
            viewport_height=viewport_height,
            wait_until=wait_until,
            wait_for_selector=wait_for_selector,
            consent_click_selector=consent_click_selector
        )
    )
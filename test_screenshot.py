#!/usr/bin/env python3
"""Quick test script for screenshot functionality."""

import sys
from pathlib import Path
import os

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.tools.screenshot import capture_screenshot_sync

def test_screenshot():
    """Test basic screenshot functionality."""
    print("Testing screenshot capture...")
    
    try:
        # Test with a simple, reliable website
        screenshot_path = capture_screenshot_sync(
            url="https://httpbin.org/html",
            full_page=True,
            viewport_width=1280,
            viewport_height=800
        )
        
        print(f"✅ Screenshot captured successfully!")
        print(f"📁 Saved to: {screenshot_path}")
        
        # Check if file exists and has content
        if Path(screenshot_path).exists():
            file_size = Path(screenshot_path).stat().st_size
            print(f"📊 File size: {file_size:,} bytes")
            
            if file_size > 1000:  # Reasonable size for a PNG
                print("✅ Screenshot appears to be valid")
                return True
            else:
                print("❌ Screenshot file is too small")
                return False
        else:
            print("❌ Screenshot file was not created")
            return False
            
    except Exception as e:
        print(f"❌ Screenshot test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_screenshot()
    sys.exit(0 if success else 1)
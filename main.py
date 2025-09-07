#!/usr/bin/env python3
"""
Main entry point for the Website Analyzer Agent.

This script provides both interactive and single-query modes for analyzing websites
using screenshot capture and GPT-5 vision analysis.
"""

import argparse
import sys
import asyncio
from pathlib import Path

# Add src to path for imports
sys.path.append(str(Path(__file__).parent / "src"))

from src.agents.website_analyzer import WebsiteAnalyzerAgent
from src.config.settings import settings

def main():
    """Main entry point with command-line argument support."""
    parser = argparse.ArgumentParser(
        description="Analyze websites using screenshot capture and GPT-5 vision analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python main.py
  
  # Single query mode
  python main.py --query "Analyze https://example.com"
  
  # With custom screenshot options
  python main.py --query "Analyze https://example.com" --full-page --wait-for ".main-content"
        """
    )
    
    parser.add_argument(
        "--query", "-q",
        type=str,
        help="Single query to analyze (non-interactive mode)"
    )
    
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        default=True,
        help="Run in interactive mode (default)"
    )
    
    parser.add_argument(
        "--validate-config",
        action="store_true",
        help="Validate configuration and exit"
    )
    
    args = parser.parse_args()
    
    # Handle configuration validation
    if args.validate_config:
        try:
            settings.validate()
            print("✅ Configuration is valid!")
            print(f"Model: {settings.MODEL_NAME}")
            print(f"API Key: {'Set' if settings.OPENAI_API_KEY else 'Not set'}")
            return 0
        except Exception as e:
            print(f"❌ Configuration error: {e}")
            return 1
    
    # Validate configuration before starting
    try:
        settings.validate()
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        print("Please check your .env file and ensure OPENAI_API_KEY is set.")
        return 1
    
    # Initialize the agent
    try:
        agent = WebsiteAnalyzerAgent()
    except Exception as e:
        print(f"❌ Failed to initialize agent: {e}")
        return 1
    
    # Handle single query mode
    if args.query:
        try:
            print("Analyzing website...")
            response = asyncio.run(agent.analyze_website(args.query))
            print(f"\nAnalysis: {response}")
            return 0
        except Exception as e:
            print(f"❌ Analysis failed: {e}")
            return 1
    
    # Run interactive mode
    try:
        agent.run_interactive()
        return 0
    except Exception as e:
        print(f"❌ Interactive mode failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
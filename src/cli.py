"""
CLI utilities and helper functions for the website analyzer.
"""

import sys
from typing import Optional
from src.agents.website_analyzer import WebsiteAnalyzerAgent
from src.config.settings import settings

class CLI:
    """Command-line interface utilities."""
    
    @staticmethod
    def print_banner():
        """Print application banner."""
        print("🌐 Website Analyzer Agent")
        print("=" * 40)
        print("Powered by OpenAI Agents SDK + GPT-5 Vision")
        print()
    
    @staticmethod
    def print_help():
        """Print help information."""
        help_text = """
Available Commands:
  • Provide any URL to analyze: "Analyze https://example.com"
  • Ask questions about websites: "What's on the OpenAI homepage?"
  • Request specific analysis: "Summarize the design of https://stripe.com"
  
Special Commands:
  • help - Show this help message
  • config - Show current configuration
  • quit/exit - Exit the application
  
Tips:
  • The agent will automatically capture screenshots of websites
  • Analysis is provided in exactly two sentences
  • Works best with public websites (no login required)
        """
        print(help_text)
    
    @staticmethod
    def print_config():
        """Print current configuration."""
        print("Current Configuration:")
        print(f"  Model: {settings.MODEL_NAME}")
        print(f"  API Key: {'✅ Set' if settings.OPENAI_API_KEY else '❌ Not set'}")
        print(f"  Max Turns: {settings.MAX_TURNS}")
        print(f"  Viewport: {settings.DEFAULT_VIEWPORT_WIDTH}x{settings.DEFAULT_VIEWPORT_HEIGHT}")
        print(f"  Screenshot Timeout: {settings.SCREENSHOT_TIMEOUT}ms")
        print()
    
    @staticmethod
    def handle_special_commands(user_input: str) -> bool:
        """
        Handle special CLI commands.
        
        Args:
            user_input: User's input string
            
        Returns:
            True if command was handled, False otherwise
        """
        command = user_input.lower().strip()
        
        if command in ['help', '?']:
            CLI.print_help()
            return True
        
        if command == 'config':
            CLI.print_config()
            return True
        
        if command in ['quit', 'exit', 'q']:
            print("👋 Goodbye!")
            sys.exit(0)
        
        return False
    
    @staticmethod
    def get_user_input(prompt: str = "You: ") -> Optional[str]:
        """
        Get user input with error handling.
        
        Args:
            prompt: Input prompt to display
            
        Returns:
            User input string or None if interrupted
        """
        try:
            return input(prompt).strip()
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            sys.exit(0)
        except EOFError:
            return None
    
    @staticmethod
    def run_interactive():
        """Run the interactive CLI."""
        CLI.print_banner()
        
        # Validate configuration
        try:
            settings.validate()
        except Exception as e:
            print(f"❌ Configuration error: {e}")
            print("Please check your .env file and ensure OPENAI_API_KEY is set.")
            sys.exit(1)
        
        # Initialize agent
        try:
            agent = WebsiteAnalyzerAgent()
        except Exception as e:
            print(f"❌ Failed to initialize agent: {e}")
            sys.exit(1)
        
        print("Ready to analyze websites! 🚀")
        print("Type 'help' for available commands.\n")
        
        while True:
            user_input = CLI.get_user_input()
            
            if not user_input:
                continue
            
            # Handle special commands
            if CLI.handle_special_commands(user_input):
                continue
            
            # Process with agent
            try:
                print("🔍 Analyzing...")
                response = agent.analyze_website(user_input)
                print(f"📝 {response}\n")
            except Exception as e:
                print(f"❌ Error: {e}\n")
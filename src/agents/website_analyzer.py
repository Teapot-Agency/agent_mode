from agents import Agent, function_tool, set_default_openai_client
from openai import AsyncOpenAI
from src.tools.screenshot import ScreenshotTool
from src.config.settings import settings

class WebsiteAnalyzerAgent:
    """Agent for analyzing websites through screenshot capture and GPT-5 vision analysis."""
    
    def __init__(self):
        """Initialize the website analyzer agent."""
        settings.validate()
        
        # Set up the OpenAI client for the Agents SDK
        client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        set_default_openai_client(client)
        
        # Create the screenshot tool using the function_tool decorator
        self.screenshot_tool = function_tool(ScreenshotTool.capture_screenshot)
        
        # System instructions for the agent
        self.system_instructions = """
You are a website analysis agent that captures and analyzes web pages visually.

CORE BEHAVIOR:
- When a user asks about a website or provides a URL, ALWAYS call the capture_screenshot tool first
- After receiving the screenshot, analyze it using your vision capabilities
- Provide EXACTLY two sentences describing what you see

ANALYSIS FOCUS:
- First sentence: Describe the page's purpose, brand, and main value proposition
- Second sentence: Highlight prominent visual elements (hero section, headlines, primary CTAs, trust signals)

RESPONSE FORMAT:
- Use exactly two sentences, no more, no less
- Be concise but informative
- Focus on actionable insights about the page's design and messaging

ERROR HANDLING:
- If screenshot capture fails, acknowledge the failure in exactly two sentences
- Suggest what might have gone wrong (timeout, blocking, etc.)

CONSTRAINTS:
- Never exceed two sentences in your response
- Always attempt screenshot capture for URL-related queries
- Focus on visual analysis, not assumptions about functionality
"""
        
        # Create the agent
        self.agent = Agent(
            name="Website Analyzer",
            model=settings.MODEL_NAME,
            instructions=self.system_instructions,
            tools=[self.screenshot_tool]
        )
    
    async def analyze_website(self, user_query: str) -> str:
        """
        Analyze a website based on user query.
        
        Args:
            user_query: User's request about analyzing a website
            
        Returns:
            Analysis response from the agent (exactly two sentences)
        """
        try:
            from agents import Runner
            # Run the agent with the user query
            result = await Runner.run(self.agent, user_query)
            return result.final_output
            
        except Exception as e:
            return f"Analysis failed due to an error: {str(e)}. Please check your API key and try again."
    
    def run_interactive(self):
        """Run the agent in interactive mode for continuous conversation."""
        print("Website Analyzer Agent started!")
        print("Ask me to analyze any website by providing a URL.")
        print("Type 'quit' or 'exit' to stop.\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("Goodbye!")
                    break
                
                if not user_input:
                    continue
                
                print("Agent: ", end="")
                import asyncio
                response = asyncio.run(self.analyze_website(user_input))
                print(response)
                print()  # Add blank line for readability
                
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")
                continue
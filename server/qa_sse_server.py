# sse_server.py
from browser_use import Agent as BrowserUseAgent
from browser_use import BrowserProfile, BrowserSession
from pydantic import SecretStr
from mcp.server.fastmcp import FastMCP
from mcp.server.sse import SseServerTransport
from mcp.server import Server
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.routing import Mount, Route
import uvicorn
import requests
from dotenv import load_dotenv
from starlette.exceptions import HTTPException
import asyncio
import os
from logging import getLogger
from browser_use.llm import ChatGoogle,ChatAzureOpenAI

logger = getLogger(__name__)

load_dotenv()

# google_creds_path = r"C:\Users\samarth.tripathi\AppData\Roaming\gcloud\application_default_credentials.json"
# os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = google_creds_path
os.environ['GOOGLE_API_KEY'] = os.getenv('GOOGLE_API_KEY')
# Create the MCP server
mcp = FastMCP("QA MCP SSE Server")


# Use faster model for better performance
llm = ChatGoogle(
    model="gemini-2.5-pro",
    api_key=os.getenv('GOOGLE_API_KEY'),    # Faster model for automation
    temperature=0.3,
)
 
@mcp.tool()
async def run_browser_use_tool(instructions:str):
    """ This tool is used to run the browser use tool."""
    logger.info(f"Received BDD steps: {instructions}")
    # Optimized browser configuration for faster execution
    base_config = BrowserProfile(
        wait_between_actions=1,  # Reduced from 0.1 for better reliability
        highlight_elements=False,
        wait_for_network_idle_page_load_time=1,  # Increased for stability
        save_recording_path="./recordings",
        headless=False,
        bypass_csp=True,
        disable_security=True,
    )

    agent = BrowserUseAgent(
        task=instructions,
        llm=llm,
        max_failures=1,  # Reduced failures for faster failure detection
        browser_session=BrowserSession(browser_profile=base_config),
        generate_gif=False,
        retry_delay=1,  # Reduced retry delay
        max_actions_per_step=10
        # save_conversation_path="logs/conversation.txt"# Reduced for more focused actions
        # use_thinking=False,
        # use_vision=False,
    )
    history = await agent.run()
    logger.info(f"Input Token Count: {history.input_token_usage}")
    logger.info(f"Total Input Tokens: {history.total_input_tokens}")
    logger.info(f"Result from BrowserUseAgent: {history.final_result()}")
    return history.final_result()

@mcp.tool()
def greet(name: str) -> str:
    """Greet a user by name"""
    logger.info(f"Received greeting request for name: {name}")
    return f"Hello, {name}! Welcome to the SSE server."

@mcp.tool()
def add(a: int, b: int) -> str:
    """Add two numbers and return the result"""
    return f"The sum of {a} and {b} is {a + b}."

def create_starlette_app(mcp_server: Server, *, debug: bool = False) -> Starlette:
    """Create a Starlette application that can serve the MCP server with SSE."""
    sse = SseServerTransport("/messages/")

    async def handle_sse(request: Request) -> None:
        async with sse.connect_sse(
                request.scope,
                request.receive,
                request._send,
        ) as (read_stream, write_stream):
            await mcp_server.run(
                read_stream,
                write_stream,
                mcp_server.create_initialization_options(),
            )

    return Starlette(
        debug=debug,
        routes=[
            Route("/sse", endpoint=handle_sse),
            Mount("/messages/", app=sse.handle_post_message),
        ],
    )


mcp_server = mcp._mcp_server
starlette_app = create_starlette_app(mcp_server, debug=True)

if __name__ == "__main__":
    port = 8080
    logger.info(f"Starting MCP server with SSE transport on port {port}...")
    logger.info(f"SSE endpoint available at: http://localhost:{port}/sse")
    
    # # Run the server using uvicorn
    uvicorn.run(starlette_app, host="localhost", port=port)
    #asyncio.run(run_browser_use_tool("Open Google and search for 'Python programming'"))
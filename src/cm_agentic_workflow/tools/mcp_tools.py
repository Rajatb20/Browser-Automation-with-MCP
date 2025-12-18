import asyncio
import os
import pandas as pd
import re
from datetime import datetime
from mcp import ClientSession
from mcp.client.sse import sse_client
from dotenv import load_dotenv
from crewai.tools import tool
from logging import getLogger
import logging

from cm_agentic_workflow.tools.prompts import REFERRAL_WORKFLOW_PROMPT

load_dotenv()

MCP_SERVER = os.getenv("MCP_SERVER_URL", "http://localhost:8080")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('error_log.txt'),
        logging.StreamHandler()
    ]
)
logger = getLogger(__name__)

async def call_mcp_tools(tool_name:str, inputs:dict):
    # SSE server URL
    server_url = f"{MCP_SERVER}/sse"
    print(f"Connecting to SSE server at {server_url}...")
    try:
        # Create the connection via SSE transport
        async with sse_client(url=server_url) as streams:
            # Create the client session with the streams
            async with ClientSession(*streams) as session:
                # Initialize the session
                await session.initialize()
                result = await session.call_tool(tool_name, inputs)
                return result.content
    except Exception as e:
        logger.error(f"Error in create_mcp_session: {e}")
        raise


@tool("Greet")
def greet(name: str):
    """Greet a person by name."""
    result = asyncio.run(call_mcp_tools("greet", {"name": name}))
    logger.info(f"Result from greet tool: {result}")


@tool("Run Browser Use Tool")
def run_browser_use_tool(application_link: str, username: str, password: str) -> str:
    """ This tool is used to run the browser use tool."""
    logger.info(f"Running browser use tool with application link: {application_link}, username: {username}")
    
    # Check if credentials are empty and fallback to env vars if needed (optional safety net, but better to rely on args)
    if not application_link:
          application_link = os.getenv("OPENEMR_URL", "https://demo.openemr.io/b/openemr/index.php")
    if not username:
          username = os.getenv("OPENEMR_USER", "admin")
    if not password:
          password = os.getenv("OPENEMR_PASS", "pass")

    try:
        steps = REFERRAL_WORKFLOW_PROMPT.format(
            application_link=application_link,
            username=username,
            password=password
        )
        
    except Exception as e:
        logger.error(f"Error in formatting prompt: {e}")
        raise Exception(f"Prompt generation failed: {e}")

    print(f"Running browser use tool with steps length: {len(steps)}")
    result = asyncio.run(call_mcp_tools("run_browser_use_tool", {"instructions": steps}))
    print(f"Result from run_browser_use_tool: {result}")
    return result

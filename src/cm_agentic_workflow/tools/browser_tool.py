from crewai.tools import tool
from browser_use import Agent as BrowserUseAgent
from dotenv import load_dotenv
from pydantic import SecretStr
from langchain_google_genai import ChatGoogleGenerativeAI
from cm_agentic_workflow.tools.prompts import REFERRAL_WORKFLOW_PROMPT, EXTRACT_FINANCIAL_DATA_PROMPT
import asyncio
import os
from logging import getLogger

logger = getLogger(__name__)

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
rag_services_url = os.getenv("RAG_SERVICES_URL")

llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", api_key=SecretStr(api_key))


async def browseruse_main(workflow_steps:str):
    agent = BrowserUseAgent(
        task=workflow_steps,
        llm=llm
    )
    history = await agent.run()
    print(f"Final result: {history.final_result()}")
    return history

@tool("Run Browser Use Tool")
def run_browser_use_tool(application_link: str, username: str, password: str, referral_id: str, mrn: str, ssn:str, address1:str, address2: str, city: str, state: str, work_phone:str) -> str:
    """ This tool is used to run the browser use tool."""
    
    print(f"Running browser use tool with application link: {application_link}, username: {username}, password: {password}")
    
    steps = EXTRACT_FINANCIAL_DATA_PROMPT.format(
        application_link="https://training.extendedcare.com/professional",
        username="abhijeet.shah@wellsky.com",
        password="Training=11",
        referral_id=referral_id,
        mrn=mrn,
        ssn=ssn,
        address1=address1,
        address2=address2,
        city=city,
        state=state,
        work_phone=work_phone
    )
    print(f"Running browser use tool with steps: {steps}")
    return asyncio.run(browseruse_main(workflow_steps=steps))
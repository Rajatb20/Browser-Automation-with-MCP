from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools.tools import CodeDocsSearchTool, FileReadTool
from crewai.knowledge.source.text_file_knowledge_source import TextFileKnowledgeSource
from cm_agentic_workflow.tools.mcp_tools import run_browser_use_tool
import os
from dotenv import load_dotenv
import warnings
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic")

load_dotenv()
GOOGLE_API_KEY=os.getenv('GOOGLE_API_KEY')

llm=LLM(
    model="gemini/gemini-2.5-flash",
    api_key=os.getenv('GOOGLE_API_KEY'),
    temperature=0,
)
 

@CrewBase
class CmAgenticWorkflow():
    """CmAgenticWorkflow crew"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'
    # agents_config = 'config/agents.yaml'
    # tasks_config = 'config/tasks.yaml'

    @agent
    def healthcare_professional(self) -> Agent:
        return Agent(
			config=self.agents_config['healthcare_professional'],
			verbose=True,
			llm=llm,
			max_iter=2,
			max_retry_limit=0,
            tools=[run_browser_use_tool],
		)

    @task
    def create_workflow_steps_with_data(self) -> Task:
        return Task(
            config=self.tasks_config['create_workflow_steps_with_data'],
            output_file='output/steps.txt',
            # max_retries=0
        )
    
    # @task
    # def edit_referral_task(self) -> Task:
    #     return Task(
    #         config=self.tasks_config['edit_referral_task'],
    #         output_file='output/patient_details.json',
    #         max_retries=0
    #     )
    
    # @task
    # def extract_financial_data(self) -> Task:
    #     return Task(
    #         config=self.tasks_config['extract_financial_data'],
    #         output_file='output/financial_data.json',
    #         max_retries=0
    #     )

    @crew
    def crew(self) -> Crew:
        """Creates the CmAgenticWorkflow crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )

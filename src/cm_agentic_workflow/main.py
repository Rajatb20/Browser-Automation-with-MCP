#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from cm_agentic_workflow.crew import CmAgenticWorkflow
from logging import getLogger

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")
logger = getLogger(__name__)

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'referral_id': '1149159',
    }
    
    try:
        myCrew = CmAgenticWorkflow().crew()
        crewOutput = myCrew.kickoff(inputs={})
        # print("-------------------Crew Output-------------------")
        # usage_metrics = myCrew.calculate_usage_metrics()
        # print(f"Usage Metrics: {usage_metrics}")
        # print(f"Crew Output: {crewOutput.token_usage}")
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs"
    }
    try:
        CmAgenticWorkflow().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        CmAgenticWorkflow().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }
    try:
        CmAgenticWorkflow().crew().test(n_iterations=int(sys.argv[1]), openai_model_name=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

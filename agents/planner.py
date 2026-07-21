import time

from langchain_core.messages import SystemMessage, HumanMessage
from models.llm import get_llm


class PlannerAgent:

    def __init__(self):

        print("Initializing Planner Agent...")

        self.llm = get_llm()

        with open(
            "prompts/planner_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:
            self.system_prompt = file.read()

        print("Planner Agent Ready.\n")

    def create_plan(self, query: str) -> str:

        print("===== Planner Started =====")

        messages = [
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=query)
        ]

        start = time.time()

        response = self.llm.invoke(messages)

        elapsed = time.time() - start

        print(f"Planner completed in {elapsed:.2f} seconds")
        print("===== Planner Finished =====\n")

        return response.content.strip()
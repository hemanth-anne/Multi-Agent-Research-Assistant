import time

from langchain_core.messages import SystemMessage, HumanMessage
from models.llm import get_llm


class ReflectionAgent:

    def __init__(self):

        print("Initializing Reflection Agent...")

        self.llm = get_llm()

        with open(
            "prompts/reflection_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:
            self.system_prompt = file.read()

        print("Reflection Agent Ready.\n")

    def review(self, report: str) -> str:

        print("===== Reflection Started =====")

        # Prevent extremely large prompts
        if len(report) > 4000:
            report = report[:4000] + "\n\n...(truncated)"

        messages = [
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=report)
        ]

        start = time.time()

        response = self.llm.invoke(messages)

        elapsed = time.time() - start

        print(f"Reflection completed in {elapsed:.2f} seconds")
        print("===== Reflection Finished =====\n")

        return response.content.strip()
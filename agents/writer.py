from langchain_core.messages import SystemMessage, HumanMessage
from models.llm import get_llm


class WriterAgent:

    def __init__(self):

        self.llm = get_llm()

        with open(
            "prompts/writer_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:
            self.system_prompt = file.read()

    def write_report(self, plan, search_results):

        formatted_results = []

        # Use only the top 3 search results
        for index, result in enumerate(search_results[:3], start=1):

            title = result.get("title", "No Title")
            url = result.get("url", "No URL")
            content = result.get("content", "")

            # Limit content length
            if len(content) > 500:
                content = content[:500] + "..."

            formatted_results.append(
                f"""
Result {index}

Title:
{title}

Summary:
{content}

Source:
{url}
"""
            )

        search_text = "\n".join(formatted_results)

        messages = [
            SystemMessage(content=self.system_prompt),
            HumanMessage(
                content=f"""
Research Plan

{plan}


Search Results

{search_text}
"""
            )
        ]

        print("Generating final report...")

        response = self.llm.invoke(messages)

        print("Final report generated.")

        return response.content
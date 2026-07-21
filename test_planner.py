from models.llm import get_llm

llm = get_llm()

prompt = """
You are a helpful assistant.

Create a 5-step research plan for Tesla AI.

Keep the answer short.
"""

print("Sending...")

response = llm.invoke(prompt)

print(response.content)
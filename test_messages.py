from langchain_core.messages import SystemMessage, HumanMessage
from models.llm import get_llm

llm = get_llm()

messages = [
    SystemMessage(content="Reply in exactly one sentence."),
    HumanMessage(content="What is AI?")
]

print("Calling...")

response = llm.invoke(messages)

print("Done!")

print(response.content)
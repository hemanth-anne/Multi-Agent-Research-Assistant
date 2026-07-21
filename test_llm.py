from models.llm import get_llm

print("Creating LLM...")

llm = get_llm()

print("Sending request to Ollama...")

response = llm.invoke("What is LangGraph?")

print("Received response:\n")

print(response.content)
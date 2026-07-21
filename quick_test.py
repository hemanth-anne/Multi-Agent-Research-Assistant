from models.llm import get_llm

llm = get_llm()

print("Before invoke")

response = llm.invoke(
    "Say hello in one sentence."
)

print("After invoke")

print(response.content)
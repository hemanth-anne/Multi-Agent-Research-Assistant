from langchain_ollama import ChatOllama


def get_llm():

    return ChatOllama(
        model="qwen2.5:7b",
        temperature=0,
        num_ctx=4096,
        num_predict=600,
    )
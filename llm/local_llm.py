from langchain_community.llms import Ollama

def load_local_llm():
    return Ollama(
        model="mistral:7b-instruct",
        temperature=0
    )

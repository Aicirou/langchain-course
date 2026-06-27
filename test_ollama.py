from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

llm = ChatOllama(
    model="qwen3.5:0.8b",
    temperature=0,
)

response = llm.invoke([HumanMessage(content="Say hello")])
print(response.content)

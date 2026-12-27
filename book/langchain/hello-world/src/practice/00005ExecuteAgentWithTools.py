import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain.agents import create_agent

groqApiKey = os.getenv("GROQ_API_KEY")
# print(groqApiKey)
os.environ["GROQ_API_KEY"] = groqApiKey

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b

@tool
def sum(a: int, b: int) -> int:
    """Sum two integers"""
    return a + b

@tool
def subtract(a: int, b: int) -> int:
    """Subract two integers"""
    return a - b

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    max_retries=2,        # Prevents infinite retry storms on 429 errors
    timeout=30,
)

agent = create_agent(
    model=llm,
    tools=[multiply, sum, subtract],
    system_prompt="Be concise. Use tools only when required.",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What is 17 * 24?"}]},
    config={"recursion_limit": 8},  # Caps max agent steps per run
)
print(result)
print(result["messages"][-1].content)

result2 = agent.invoke(
    {"messages": [{"role": "user", "content": "What is the addition of 17 and 24?"}]},
    config={"recursion_limit": 8},  # Caps max agent steps per run
)
print(result2["messages"][-1].content)

result3 = agent.invoke(
    {"messages": [{"role": "user", "content": "What is the subtract of 17 and 24?"}]},
    config={"recursion_limit": 8},  # Caps max agent steps per run
)
print(result3["messages"][-1].content)

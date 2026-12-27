import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain.agents import create_agent

groqApiKey = os.getenv("GROQ_API_KEY")
# print(groqApiKey)
os.environ["GROQ_API_KEY"] = groqApiKey

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    max_retries=2,        # Prevents infinite retry storms on 429 errors
    timeout=30,
)

agent = create_agent(
    model=llm,
    tools=[],
    system_prompt="Be concise. Use tools only when required.",
)
print(agent)
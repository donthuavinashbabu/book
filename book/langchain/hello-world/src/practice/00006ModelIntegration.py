import os
from dotenv import load_dotenv
load_dotenv()

groqApiKey = os.getenv("GROQ_API_KEY")
os.environ["GROQ_API_KEY"] = groqApiKey

# Calling groq gpt model
from langchain_groq import ChatGroq
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    max_retries=2,        # Prevents infinite retry storms on 429 errors
    timeout=30,
)
result = llm.invoke("What is the capital of France?")
print(result)
print(result.content)

# Calling open ai gpt model
# Getting - Error code: 429 - You have no credits remaining
# from langchain.chat_models import init_chat_model
# model = init_chat_model("gpt-4.1")
# print(model)
# result = model.invoke("What is the capital of France?")
# print(result.content)

# Calling open ai gpt model
from langchain_openai import ChatOpenAI
openaiApiKey = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_API_KEY"] = openaiApiKey
model = ChatOpenAI(model="gpt-4.1", temperature=0)
print(model)
result = model.invoke("What is the capital of France?")
print(result.content)

# Calling anthropic claude model
# Getting - 400 Your credit balance is too low to access the Anthropic API
# from langchain_anthropic import ChatAnthropic
# anthropicApiKey = os.getenv("ANTHROPIC_API_KEY")
# os.environ["ANTHROPIC_API_KEY"] = anthropicApiKey
# model = ChatAnthropic(model="claude-3-5-sonnet-20261212", temperature=0)
# print(model)
# result = model.invoke("What is the capital of France?")
# print(result.content)

# Calling google gemini model
# Getting - Error code: 429 - You have no credits remaining
# from langchain.chat_models import init_chat_model
# geminiApiKey = os.getenv("GOOGLE_API_KEY")
# os.environ["GEMINI_API_KEY"] = geminiApiKey
# model = init_chat_model("google_genai:gemini-2.5-flash-lite")
# print(model)
# result = model.invoke("What is the capital of France?")
# print(result.content)
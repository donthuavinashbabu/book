import os
from dotenv import load_dotenv
load_dotenv()

openAiApiKey = os.getenv("OPENAI_API_KEY")
print(f"{openAiApiKey}")
os.environ["OPENAI_API_KEY"]= openAiApiKey
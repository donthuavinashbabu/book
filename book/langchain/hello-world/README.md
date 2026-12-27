# LangChain Hello World

## Pre Requisites
* Python `3.12` (`.python-version`, `requires-python = ">=3.12"`)
* `uv` Python package and project manager
* `.env` file in `hello-world/` containing the required Application Programming Interface (API) keys

## uv Commands
* Initialize project
```
uv init
```
* Create virtual environment
```
uv venv
```
* Activate virtual environment
```
.venv\Scripts\activate
```
* Install dependencies from `requirements.txt`
```
uv add -r requirements.txt
```
* Add an individual library
```
uv add library-name
```
* Sync dependencies from `pyproject.toml` and `uv.lock`
```
uv sync
```

## Dependencies
* [pyproject.toml](pyproject.toml)
* [requirements.txt](requirements.txt)

## Properties
* Create a `.env` file in `hello-world/` (ignored by git) with:
```
OPENAI_API_KEY=<your-openai-api-key>
GROQ_API_KEY=<your-groq-api-key>
```
* `OPENAI_API_KEY` is used by `00002getEnvironmentVariable.py`.
* `GROQ_API_KEY` is used by `00003AgentWithoutTools.py`, `00004AgentWithTools.py`, and `00005ExecuteAgentWithTools.py`.

## Files
* [00001langchainVersion.py](src/practice/00001langchainVersion.py) - Prints the installed LangChain version (`langchain.__version__`).
* [00002getEnvironmentVariable.py](src/practice/00002getEnvironmentVariable.py) - Loads `.env` with `python-dotenv`, reads `OPENAI_API_KEY`, prints it, and sets `os.environ["OPENAI_API_KEY"]`.
* [00003AgentWithoutTools.py](src/practice/00003AgentWithoutTools.py) - Loads `GROQ_API_KEY`, configures `ChatGroq` (`openai/gpt-oss-20b`, `temperature=0`, `max_retries=2`, `timeout=30`), creates an agent with `create_agent` and `tools=[]`, and prints the agent.
* [00004AgentWithTools.py](src/practice/00004AgentWithTools.py) - Defines `@tool` functions (`multiply`, `sum`, `subtract`), attaches them to `create_agent` with `ChatGroq` (`openai/gpt-oss-20b`), and prints the agent.
* [00005ExecuteAgentWithTools.py](src/practice/00005ExecuteAgentWithTools.py) - Creates the `ChatGroq` agent with `multiply`, `sum`, and `subtract` tools and calls `agent.invoke(...)` with `recursion_limit: 8` for multiplication, addition, and subtraction prompts.
* [pyproject.toml](pyproject.toml)
* [requirements.txt](requirements.txt)
* [scratchpad.txt](scratchpad.txt)

## Run using uv
```
uv run src\practice\00001langchainVersion.py
uv run src\practice\00002getEnvironmentVariable.py
uv run src\practice\00003AgentWithoutTools.py
uv run src\practice\00004AgentWithTools.py
uv run src\practice\00005ExecuteAgentWithTools.py
```

## Run using activated virtual environment
```
.venv\Scripts\activate
python src\practice\00001langchainVersion.py
```

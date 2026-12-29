# Agentic AI Project Folder Structure
---
𝟭. 𝗣𝗿𝗼𝗷𝗲𝗰𝘁 𝘀𝗲𝘁𝘂𝗽
→ README.md, pyproject.toml, .gitignore, Dockerfile, docker-compose.yml
→ .github/ runs lint, tests and evals on every pull request
→ configs/ keeps agent and model settings out of the code

Caveat: never commit .env. Share a .env.example instead.

𝟮. 𝘀𝗿𝗰/𝗮𝗴𝗲𝗻𝘁/ + 𝘀𝗿𝗰/𝘁𝗼𝗼𝗹𝘀/
→ The agent loop (graph, state, memory) apart from the actions it can take
→ Use it for: adding a tool without touching the agent loop

𝟯. 𝘀𝗿𝗰/𝗹𝗹𝗺/ + 𝘀𝗿𝗰/𝗽𝗿𝗼𝗺𝗽𝘁𝘀/
→ Model clients behind one interface, prompts stored as versioned files
→ Use it for: swapping models or prompts without a refactor

𝟰. 𝘀𝗿𝗰/𝗴𝘂𝗮𝗿𝗱𝗿𝗮𝗶𝗹𝘀/
→ Input filters and output checks in their own module
→ Use it for: safety rules you can test and audit

𝟱. 𝘀𝗿𝗰/𝗼𝗯𝘀𝗲𝗿𝘃𝗮𝗯𝗶𝗹𝗶𝘁𝘆/
→ Traces and logs for every step and tool call
→ Use it for: finding out why the agent did what it did

𝟲. 𝘀𝗿𝗰/𝗮𝗽𝗶/
→ The HTTP layer (e.g. FastAPI) that ships the agent as a service

𝟳. 𝘁𝗲𝘀𝘁𝘀/ + 𝗲𝘃𝗮𝗹𝘀/
→ Tests ask: does the code work?
→ Evals ask: does the agent answer well?

Caveat: you need both. Passing tests don't mean good answers.

𝟴. 𝘀𝗰𝗿𝗶𝗽𝘁𝘀/, 𝗱𝗮𝘁𝗮/, main.py
→ scripts/ runs one-off jobs, like loading docs into the vector DB
→ data/ holds the knowledge base, and main.py is the single entry point

𝗧𝗵𝗲 𝘁𝗮𝗸𝗲𝗮𝘄𝗮𝘆: a clean structure turns a demo into something a team can maintain.
𝗠𝘆 𝗮𝗱𝘃𝗶𝗰𝗲: add guardrails/, observability/ and evals/ on day one. They're much harder to bolt on later.

---
![picture](img/agentic-ai-folder-structure.gif)
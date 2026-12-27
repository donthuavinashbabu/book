## 6 component of Harness Engineering
- Agent loop (or) Agent Execution Loop
- Context management
- Tools & Skills
- Permissions (or) Execution environment & sandboxing
- Memory, state & checkpointing
- Verification (or) Evaluation & feedback loops
- AI Safety & Security
- Observability & Cost

---
# Agent loop
- Agent loop is the core of Harness Engineering.
- Moves the task forward one step at a time

## Context management
- Model only know what is in it's context window. That window has size limit
- Instead of loading whole repo, harness loads only what model asked for. Loads markdown file like CLAUDE.md that is relevant to task. Also required documents that helps with step. Replaces long tasks with shorter summary

## Tools
- Harness let the model make tool calls to get more information

## Memory
- `MEMORY.md` Carries information across sessions

## Permissions
- Decides what agent can and cannot. Like what need human sign off

## Verification
- Check before and after to make sure task is completed correctly

---
![Engineering LLM Step by Step](img/engineering-llm.jpeg)
---
![Harness Engineering](img/harness-engineering.jpeg)
---
- AI Agent = LLM + Harness Engineering
- LLM provides intelligence
- Harness provides - Infrastructure, control mechanism
- LLM and Harness together make a powerful agent useful and reliable
- Below is diagram of AI Agent with Harness Engineering
![picture](img/ai-agent-with-harness.jpeg)
- Better harness means better agent without changing LLM
---

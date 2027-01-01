# Build AI System
---
Step 1 - LLMs (Large Language Models)
• These are the brains of the system.
• Examples: GPT (OpenAI), Gemini, Claude etc.
• They generate answers, understand queries, and perform reasoning.

Step 2 - Frameworks
• Frameworks help you connect the LLM with data, tools, and apps.
• Examples: LangChain, Llama Index, Haystack, Txtai.
• They act like a toolkit so you don't have to build everything from scratch.

Step 3 - Vector Databases
• LLMs can't remember everything. They need a memory system.
• Vector databases store "embeddings" (numerical representations of text).
• Examples: Pinecone, Weaviate, Chroma, Milvus, Qdrant.
• They make searching fast and relevant (like Google search but for your private data).

Step 4 - Data Extraction
• Your AI needs real-world data inputs.
• Tools like Crawl4AI, FireCrawl, ScrapeGraphAI, Docling, LlamaParse help:

- Scrape websites
- Extract PDFs, docs, or tables
- Clean and structure messy data

Step 5 - Open LLMs Access
• Instead of calling proprietary APIs, you can run LLMs locally or via open-source providers.
• Examples: Hugging Face, Ollama etc.

Step 6 - Text Embeddings
• To store text in databases, you must first convert it into numbers (vectors).
• Tools like OpenAI Embeddings, SBERT, Voyage AI etc handle this.
• Embeddings allow semantic search (finding meaning, not just keywords).

Step 7 - Evaluation
• Once built, you must test and improve your system.
• Tools: Giskard, Ragas, Trulens.
• They measure:

- Accuracy
- Hallucinations (wrong answers)
- Relevance of results

✅ Final Flow in Simple Words:

1. Choose a model (LLM).
2. Connect it with a framework.
3. Collect data and extract it properly.
4. Turn data into embeddings and store them in a vector DB.
5. Give the LLM access to search that DB.
6. Use open access tools if you want local/cheap models.
7. Continuously evaluate and refine.

You can apply this framework in your company to design and deploy powerful AI solutions for your business.
---
![picture](img/build-ai-system.gif)

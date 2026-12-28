# RAG vs Jev RAG
---
RAG retrieves. Jev reranks and filters what matters.

Retrieving relevant documents is only part of building a reliable RAG system.

What if, before sending retrieved context to the LLM, you could rerank candidates and filter out information that shouldn't be used?

That's where Jev + RAG introduces an additional layer.

🔵 Traditional RAG
A typical RAG pipeline looks like this:
• User submits a query.
• Documents are converted into embeddings.
• Vector database retrieves relevant chunks.
• Top-K context is passed to the LLM.
• LLM generates the final response.
It's simple, efficient, and works well for many knowledge-based applications.

🟢 Jev + RAG
The pipeline adds a reranking and gating step after retrieval:
• Retrieve candidate documents from the vector database.
• Pass Top-K candidates through Jev.
• Rerank and gate the retrieved context.
• Filter information that shouldn't be used.
• Pass the selected context to the LLM.
• Generate the final response.

Vector retrieval alone doesn't guarantee that every retrieved chunk is relevant, trustworthy, or suitable for the final answer.

Adding a reranking and gating layer can help improve context selection before generation.

The goal isn't simply to retrieve more documents.

It's to provide the LLM with better-selected context.

Save this comparison if you're exploring advanced RAG architectures.
---
![picture](img/1798166902101.gif)

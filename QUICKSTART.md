# Quick Start Guide

## Setup (5 minutes)

1. **Install dependencies:**
   ```bash
   pip install openai chromadb
   ```

2. **Set your OpenAI API key:**
   ```bash
   export OPENAI_API_KEY='sk-...'
   ```
   Or the system will prompt you when you run it.

3. **Run the system:**
   ```bash
   python main.py
   ```

## Example Session

```
============================================================
Setting up Agentic RAG System
============================================================

1. Loading and chunking documents...
   Loaded 3 documents
   Created 31 chunks

2. Initializing vector store...
   Found 0 existing documents

3. Generating embeddings and storing in ChromaDB...
   Processed 31/31 chunks
   Successfully added 31 chunks to vector store

4. Initializing agentic RAG system...

============================================================
Setup Complete!
============================================================
Documents indexed: 31
Agent features: Tool Calling, Self-Reflection, Grounded Answers

============================================================
Agentic RAG Chat Interface
============================================================
Commands:
  'quit' or 'exit' - Exit the chat
  'verbose on/off' - Toggle verbose mode
  'clear' - Clear conversation history
============================================================

You: What are the main types of machine learning?
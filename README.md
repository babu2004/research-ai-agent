# Autonomous Research AI Agent

An AI-powered research assistant built from scratch using Python, Ollama, and Gradio. The agent can perform research, answer questions, use tools, store knowledge in memory, retrieve previously learned information, and generate downloadable research reports.

This project was built as part of my AI Engineering learning journey to understand how real AI agents are designed, implemented, and deployed.

---

## Features

### AI Chat

* Conversational AI powered by a local LLM using Ollama
* Maintains conversation context
* Supports general question answering

### Intent Classification

* Automatically classifies user requests
* Routes requests to the correct tool or workflow

### Tool Calling

* Calculator Tool
* Time Tool
* Weather Tool

### Research Workflow

* Researches user-provided topics
* Generates structured research reports
* Includes:

  * Overview
  * Key Concepts
  * Real-World Applications
  * Future Trends
  * Sources

### Memory System

* Stores generated research reports
* Saves knowledge to persistent storage
* Retrieves relevant information from memory

### Basic RAG (Retrieval-Augmented Generation)

* Searches stored knowledge
* Uses retrieved context to answer questions
* Falls back to LLM responses when memory is unavailable

### Provider Abstraction Layer

* Decouples the AI agent from specific LLM providers
* Currently supports Ollama
* Designed for future Groq/OpenAI integration

### Gradio User Interface

* Browser-based chat interface
* Download generated research reports
* User-friendly interaction experience

---




## Project Architecture

![Architecture](images/architecture.png)

---

## Project Structure

research-ai-agent/

├── app.py

├── agent.py

├── tools.py

├── research_tool.py

├── memory_tools.py

├── config.py

├── memory.json

├── reports/

├── llm/

│   ├── provider.py

│   └── ollama_provider.py

└── requirements.txt

---

## Technologies Used

* Python
* Ollama
* Qwen2.5-Coder 3B
* Gradio
* Requests
* JSON
* DuckDuckGo Search
* Git & GitHub

---

## Example Workflow

User:
Research Physical AI

↓

Agent:

1. Searches the web
2. Collects sources
3. Generates a structured report
4. Saves report to memory
5. Creates downloadable markdown file

---

## Skills Demonstrated

* AI Agent Development
* LLM Integration
* Tool Calling
* Prompt Engineering
* Intent Routing
* Research Workflows
* Memory Systems
* Basic RAG
* Software Architecture
* Provider Abstraction
* Gradio UI Development

---

## Future Improvements

* Semantic Search using Embeddings
* Vector Database Integration
* Advanced RAG Pipelines
* Multi-Agent Systems
* Cloud Deployment
* Multiple LLM Providers

---


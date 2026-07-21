## Multi-Agent Research Assistant

An AI-powered research assistant built using **LangGraph**, **Ollama**, **Tavily Search**, and **Streamlit**. The application employs a multi-agent architecture where specialized AI agents collaborate to plan research, retrieve information, generate comprehensive reports, and perform self-reflection to improve response quality.

##  Overview

The Multi-Agent Research Assistant is designed to automate the research workflow by decomposing complex user queries into smaller tasks handled by specialized AI agents.

Instead of relying on a single LLM call, the application follows an orchestrated workflow:

1. **Planner Agent** – Creates a structured research plan.
2. **Search Agent** – Retrieves relevant information from the web using Tavily.
3. **Writer Agent** – Generates a structured research report.
4. **Reflection Agent** – Evaluates the report for completeness and determines whether additional research is required.

## Features

-  Multi-Agent Architecture
-  LangGraph Workflow Orchestration
-  Tavily Web Search Integration
-  Local LLM using Ollama (Qwen2.5)
-  Automated Research Report Generation
-  Reflection & Self-Evaluation Agent
-  Iterative Research Loop
-  ChatGPT-style Streamlit Interface
-  Session-based Conversation Memory
-  Download Research Reports


## Technologies Used:-

 Python: Programming Language 
 LangGraph: Multi-Agent Workflow 
 LangChain: LLM Utilities 
 Ollama: Local LLM Runtime 
 Qwen2.5: Language Model 
 Tavily API: Web Search 
 Streamlit: User Interface 

## Workflow

1. User enters a research query.
2. Planner Agent creates a research strategy.
3. Search Agent retrieves relevant information.
4. Writer Agent generates a structured report.
5. Reflection Agent evaluates report quality.
6. If necessary, the graph loops back for additional research.
7. Final report is displayed and available for download.

## Future Enhancements

- Persistent Vector Memory (FAISS/ChromaDB)
- Streaming Responses
- FastAPI Backend
- Docker Deployment
- Azure Cloud Deployment
- Multi-user Authentication
- PDF Report Export
- Citation Generation

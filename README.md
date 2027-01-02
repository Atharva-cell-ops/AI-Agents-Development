# AI Agents Development

Step-by-step Python projects learning LLMs, tools, RAG, MCP servers, AI agents, task decomposition, and persistent semantic memory (powered by Ollama + OpenAI SDK + FastMCP).

## Folder Structure

| Folder | Description |
| :--- | :--- |
| `01_Day1/` | First LLM call with streaming (`Day1.py`, `assistant.py`) |
| `02_Day2/` | Multi-turn chat loop with conversation history (`assistant.py`) |
| `03_Day4_Tools/` | Basic Python tool functions (`tools.py`, `test_tools.py`) |
| `04_Day5_File_Tools/` | Assistant with file reading, time, dice, and password tools |
| `05_RAG/` | Text documents, retriever, embeddings, and cosine similarity |
| `06_MCP_Server/` | FastMCP server (`server.py`), client (`mcp_client.py`), and MCP agent |
| `07_AI_Agent/` | Planner/executor/loop agent architecture with shared state |
| `08_Task_Agent/` | Task decomposition planner (`task_planner.py`) and runner |
| `09_Memory_Engineering/` | Self-contained agent with SQLite semantic memory (`memory.db`) and memory extractor |
| `10_Advanced_Rag/` | Chunking, embeddings, semantic & hybrid search, reranking, Chroma vector store, answer generation, evaluation, and interactive CLI (`main.py`) |
| `Weather MCP Server/` | Multi-server FastMCP weather server (`server.py` with tool & prompt), client (`mcp_client.py`), registry (`mcp_manager.py`), prompt/resource demo (`resource_demo.py`), state (`state.py`), schema-aware planner (`planner.py`), executor (`executor.py`), loop (`loop.py`), and runner (`runner.py`) |
| `Multi_Agent_System/` | Research (`research_agent.py`), coding (`coding_agent.py`), reviewer (`reviewer_agent.py`), shared state (`state.py`), orchestrator (`manager.py`), CLI (`main.py`), and async parallel demo (`parellel_demo.py`) |

## Quick Run Commands

Run from the root folder (`AI-Agents-Development`):

```powershell
# Day 1 - Basic streaming LLM call
.\.venv\Scripts\python.exe 01_Day1\Day1.py

# Day 2 - Chat assistant with history
cd 02_Day2; ..\.venv\Scripts\python.exe assistant.py

# Day 4 - Tools test
.\.venv\Scripts\python.exe 03_Day4_Tools\test_tools.py

# Day 5 - Assistant with file tools
cd 04_Day5_File_Tools; ..\.venv\Scripts\python.exe assistant.py

# RAG - Retriever & similarity
.\.venv\Scripts\python.exe 05_RAG\test_retriever.py
.\.venv\Scripts\python.exe 05_RAG\rag.py

# MCP Server - Test client & agent
.\.venv\Scripts\python.exe 06_MCP_Server\test_client.py
.\.venv\Scripts\python.exe 06_MCP_Server\agent.py

# AI Agent (simple version)
.\.venv\Scripts\python.exe 07_AI_Agent\agent.py

# Task Agent
.\.venv\Scripts\python.exe 08_Task_Agent\test_task_planner.py
.\.venv\Scripts\python.exe 08_Task_Agent\runner.py

# Memory Engineering Agent (SQLite semantic memory)
.\.venv\Scripts\python.exe 09_Memory_Engineering\runner.py

# Advanced RAG - Chunking, Semantic/Hybrid Search, Reranking & Chroma CLI
.\.venv\Scripts\python.exe 10_Advanced_Rag\test_rag.py
.\.venv\Scripts\python.exe 10_Advanced_Rag\main.py

# Weather MCP Server (uses memory/answer helpers from 09_Memory_Engineering)
$env:PYTHONPATH="09_Memory_Engineering"; .\.venv\Scripts\python.exe "Weather MCP Server\runner.py"

# Multi-Agent System (Research -> Code -> Review)
.\.venv\Scripts\python.exe Multi_Agent_System\main.py
```

## Notes
- Shared configuration lives in `.env` (`BASE_URL`, `API_KEY`, `MODEL`).
- All dependencies (`openai`, `python-dotenv`, `numpy`, `fastmcp`) are installed in `.venv`.

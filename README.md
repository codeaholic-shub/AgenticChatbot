# End-to-End Agentic AI Chatbot

An end-to-end Agentic AI Chatbot built using LangGraph, LLMs, Tools, and Streamlit. The application follows a graph-based workflow where each node performs a specialized task and maintains a shared state throughout the execution.

## Architecture

```text
┌─────────────────┐
│   Streamlit UI  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  LangGraph App  │
│  (Workflow)     │
└────────┬────────┘
         │
    Nodes & Edges
         │
 ┌───────┼────────┐
 ▼       ▼        ▼
Agent  Tool  Retrieval
Node   Node    Node
         │
         ▼
       LLMs
```

## Core Components

### 1. UI (Streamlit)
- Provides the chat interface.
- Captures user queries.
- Streams responses in real-time.
- Displays intermediate reasoning and outputs.

### 2. Graph (LangGraph)
- Orchestrates the entire workflow.
- Defines the execution path using nodes and edges.
- Supports branching, looping, and conditional routing.
- Maintains application state across the workflow.

### 3. Nodes
- Independent functional units in the graph.
- Each node performs a specific task.
- Examples:
  - Query Understanding
  - Tool Calling
  - Retrieval
  - Response Generation
  - Validation

### 4. LLMs
- Power the reasoning and decision-making process.
- Used for:
  - Intent detection
  - Planning
  - Tool selection
  - Answer generation
  - Summarization

### 5. State
- Shared memory across all nodes.
- Stores:
  - User query
  - Chat history
  - Intermediate outputs
  - Tool responses
  - Final answer

### 6. Tools
- External capabilities available to the agent.
- Examples:
  - Web Search
  - Vector Database Retrieval
  - APIs
  - Database Queries
  - Custom Python Functions

## Workflow

1. User submits a query through Streamlit.
2. Query enters the LangGraph workflow.
3. State is initialized and passed across nodes.
4. LLM analyzes the request.
5. Relevant tools are selected and executed.
6. Results are stored in state.
7. LLM synthesizes the final response.
8. Response is streamed back to the user.

## Tech Stack

- Python
- Streamlit
- LangGraph
- LangChain
- OpenAI / Gemini / Claude
- Vector Database
- External Tools & APIs

## Key Features

- Graph-based Agentic Workflow
- Stateful Execution
- Multi-step Reasoning
- Tool Calling
- Retrieval-Augmented Generation (RAG)
- Real-time Streaming UI
- Modular and Extensible Architecture
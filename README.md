# 🤖 LangGraph Agentic AI Chatbot

> **A Stateful Agentic AI Chatbot powered by LangGraph, Groq LLMs, and Streamlit.**

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic%20Workflow-green)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![Groq](https://img.shields.io/badge/LLM-Groq-orange)

---

## 📖 Overview

This project demonstrates how to build an **End-to-End Agentic AI Chatbot** using a graph-based architecture.

Unlike traditional chatbots that follow a linear execution flow, this application leverages **LangGraph** to create a **stateful workflow** where nodes, edges, tools, and LLMs collaborate to process user requests intelligently.

The project is designed to showcase modern Agentic AI concepts such as:

* Graph-based orchestration
* Stateful execution
* Modular node architecture
* LLM integration
* Streamlit-based conversational UI
* Extensible workflow design

---

## 🎯 Features

✅ Streamlit Chat Interface

✅ Groq LLM Integration

✅ LangGraph Stateful Workflow

✅ Modular Node-Based Architecture

✅ Shared State Management

✅ Graph Execution Engine

✅ Extensible Design for Tools & Agents

✅ Production-Ready Folder Structure

---

## 🏗️ Architecture

```text
┌────────────────────────────┐
│       Streamlit UI         │
└─────────────┬──────────────┘
              │
              ▼
┌────────────────────────────┐
│      LangGraph Engine      │
│  Stateful Workflow Graph   │
└─────────────┬──────────────┘
              │
      ┌───────┴────────┐
      ▼                ▼
┌───────────┐   ┌───────────┐
│  Nodes    │   │  State    │
└─────┬─────┘   └─────┬─────┘
      │               │
      ▼               ▼
┌────────────────────────────┐
│         Groq LLM           │
└────────────────────────────┘
```

### Core Components

#### UI Layer

* Built using Streamlit
* Accepts user queries
* Displays AI responses
* Supports interactive conversations

#### Graph Layer

* Implemented using LangGraph
* Manages workflow execution
* Connects nodes through edges
* Controls state transitions

#### Nodes

Independent functional units responsible for:

* Query processing
* Reasoning
* Response generation
* Tool execution

#### State

Maintains:

* User inputs
* Intermediate outputs
* Final responses

#### LLM Layer

Uses Groq-hosted models for:

* Natural language understanding
* Response generation
* Reasoning

---

## 🔄 Workflow

```text
User Query
     │
     ▼
Streamlit UI
     │
     ▼
Graph Initialization
     │
     ▼
State Creation
     │
     ▼
Chatbot Node
     │
     ▼
Groq LLM
     │
     ▼
Response Generation
     │
     ▼
State Update
     │
     ▼
Streamlit UI
```

---

## 📂 Project Structure

```text
langgraph-agentic-chatbot/
│
├── app.py
│
├── src/
│   └── langgraphagenticai/
│
│       ├── graph/
│       │   └── graph_builder.py
│       │
│       ├── nodes/
│       │   └── basic_chatbot_node.py
│       │
│       ├── state/
│       │   └── state.py
│       │
│       ├── LLMs/
│       │   └── groqllm.py
│       │
│       ├── ui/
│           └── streamlitui/
│
├── requirements.txt
│
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <your-repository-url>
cd <project-folder>
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Setup Groq API Key

Create a Groq API Key:

https://console.groq.com/keys

You can either:

### Option 1

Paste API Key directly in the UI

### Option 2

Set Environment Variable

Windows:

```bash
set GROQ_API_KEY=your_api_key
```

Linux / Mac:

```bash
export GROQ_API_KEY=your_api_key
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

Application URL:

```text
http://localhost:8501
```

---

## 📸 Application Preview

### Chat Interface

![alt text](image.png)

```text
assets/chatbot-ui.png
```

---

## 🧠 Technologies Used

* Python
* Streamlit
* LangGraph
* LangChain
* Groq
* LLMs
* Stateful Graph Workflows

---

## 🚀 Future Enhancements

* Multi-Agent Architecture
* Tool Calling
* RAG Integration
* Web Search
* Memory Management
* Agent Routing
* MCP Integration
* Human-in-the-Loop Workflows

---

## ❓ FAQs

### What is LangGraph?

LangGraph is a framework for building stateful and multi-step AI workflows using graph-based execution.

---

### Why LangGraph over LangChain Chains?

LangGraph provides:

* Stateful execution
* Conditional routing
* Cyclic workflows
* Agent orchestration

which are difficult to implement using traditional chains.

---

### What is an Agentic AI Workflow?

Agentic AI workflows enable AI systems to:

* Plan
* Reason
* Decide
* Use tools
* Execute actions

instead of simply generating text responses.

---

### Which LLM is used?

Groq-hosted Llama models.

Example:

```text
llama-3.1-8b-instant
```

---

### Can I extend this project?

Absolutely.

You can easily add:

* Retrieval Augmented Generation (RAG)
* Tool Calling
* Search Engines
* Multi-Agent Systems
* Databases
* External APIs

---

## 🤝 Connect

If you're passionate about Agentic AI, LLM Engineering, LangGraph, and AI Systems:

### ☕ Coffee Catch-Up & Discuss AI

Feel free to connect, collaborate, and exchange ideas around building real-world AI applications.

---

## ⭐ Support

If you found this project useful:

⭐ Star the repository
🍴 Fork the project
💡 Share feedback
🚀 Build something amazing

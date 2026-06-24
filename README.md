# 💰 Financial AI Agent using LangGraph & MCP

An AI-powered Financial Assistant built using **LangGraph**, **OpenAI GPT-4o**, **MCP (Model Context Protocol)**, and **Streamlit**.

The agent intelligently understands user intent and routes queries to the appropriate workflow using LangGraph's conditional routing capabilities.

## 🚀 Features

### 📈 Stock Analysis

* Fetch real-time stock information using Yahoo Finance MCP.
* Extract stock ticker symbols automatically from user queries.
* Summarize stock information in a user-friendly format.

### 📰 Market News

* Fetch the latest company-specific news using Yahoo Finance MCP.
* Summarize news into concise bullet points.

### 💰 SIP Calculator

* Calculate future value of Systematic Investment Plans (SIP).
* Uses a custom-built Local MCP Server.
* Extracts investment amount, return rate, and duration automatically from natural language queries.

### 🧠 Intelligent Intent Routing

The application identifies user intent and dynamically routes requests using LangGraph.

Supported intents:

* Stock Analysis
* Market News
* SIP Calculation

Unsupported queries are handled gracefully through a dedicated fallback workflow.

---

## 🏗️ Architecture

```text
                User Query
                     |
                     v
              find_intent()
                     |
     ---------------------------------
     |               |              |
     v               v              v
Stock Analysis   Market News   SIP Calculator
     |               |              |
     v               v              v
Yahoo Finance   Yahoo Finance   Local MCP Server
     MCP             MCP
     |               |              |
     --------------------------------
                     |
                     v
               Final Response
```

---

## 🛠️ Tech Stack

### AI & Orchestration

* LangGraph
* LangChain
* OpenAI GPT-4o

### MCP (Model Context Protocol)

* Local MCP Server (SIP Calculator)
* Yahoo Finance MCP Server

### Frontend

* Streamlit

  <img width="960" height="540" alt="{49146A32-1CF1-4BA4-B8BD-8A657C3FF5C1}" src="https://github.com/user-attachments/assets/b9224ec2-3b3f-4c23-b87a-498f057fa7f9" />


### Backend

* Python
* Asyncio

### Validation

* Pydantic

---

## 📂 Project Structure

```text
Financial-AI-Agent/
│
├── app.py                  # Streamlit Frontend
├── backend_finance.py      # LangGraph Workflow
├── sip_server.py           # Local MCP Server
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Workflow

### Step 1

User enters a financial query.

Example:

```text
What is Apple's stock price?
```

### Step 2

LangGraph routes the query through the Intent Classifier.

### Step 3

Based on intent:

* Stock Query → Stock Analysis Node
* News Query → Market News Node
* SIP Query → SIP Calculator Node

### Step 4

Relevant MCP tool is invoked.

### Step 5

Response is returned to the user.

---

## 🔌 MCP Integration

### Local MCP Server

Custom-built MCP Server providing:

```text
calculate_sip()
```

Used for SIP calculations.

### Yahoo Finance MCP Server

Provides:

```text
get_stock_info()
get_stock_news()
```

Used for stock information and market news retrieval.

---

## 📊 Example Queries

### Stock Analysis

```text
What is Apple's stock price?
```

### Market News

```text
Latest news about Tesla
```

### SIP Calculation

```text
What if I invest ₹10,000 monthly for 10 years at 12% return?
```

---

## 🔮 Future Enhancements

* Portfolio Analysis
* Mutual Fund Analysis
* Financial Planning Agent
* Multi-Agent Architecture
* Conversation Memory
* Interactive Charts & Dashboards
* Additional Financial MCP Tools
* Real-time Streaming Responses

---

## 📌 Key Concepts Demonstrated

* LangGraph Conditional Routing
* MCP Integration
* Local & Remote MCP Servers
* OpenAI Function Calling
* Structured Output using Pydantic
* Financial Workflow Automation
* Streamlit-based AI Application

---

## 👨‍💻 Author

Abhishek Nirankari


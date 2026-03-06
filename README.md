# 🤖 AI Report Generation System

A **Multi-Agent AI framework** that allows users to query a SQLite database using **natural language** and automatically generate **data analysis reports and PDF summaries**.

The system uses **LangChain + LangGraph agents + Ollama Llama3 local LLM** to process user questions, generate SQL queries, analyze results, and produce professional reports.

---

# 🚀 Features

- 🤖 **Multi-Agent Architecture**
- 🧠 **Local LLM using Ollama (Llama3)**
- 🔗 **LangChain Integration**
- 🧭 **LangGraph Agent Workflow**
- 🗄️ **Natural Language → SQL Query Generation**
- 📊 **AI Powered Data Analysis**
- 📄 **Automated PDF Report Generation**
- 🌐 **FastAPI Backend API**
- 📊 **Streamlit Interactive Dashboard**
- 💻 **HTML Web Interface**
- 🗂️ **SQLite Database Integration**

---

# 🏗️ System Architecture

The system follows a **multi-agent workflow**:

```
User Question
      │
      ▼
User Interface
(Streamlit / HTML)
      │
      ▼
FastAPI Backend
      │
      ▼
LangGraph Orchestrator
      │
 ┌────┼────────────┐
 ▼    ▼            ▼
QueryAgent  AnalysisAgent  PDFAgent
      │        │            │
      ▼        ▼            ▼
   SQL Query  Insights   PDF Report
```

---

# 🤖 Agents

### 1️⃣ QueryAgent
- Converts natural language into SQL
- Executes queries on SQLite database
- Returns structured results

### 2️⃣ AnalysisAgent
- Analyzes query results using LLM
- Generates insights and summaries
- Provides business intelligence analysis

### 3️⃣ PDFAgent
- Generates formatted PDF reports
- Includes summary, SQL query, and results
- Uses **ReportLab**

### 4️⃣ OrchestratorAgent
- Built using **LangGraph**
- Manages the workflow between agents

---

# 📂 Project Structure

```
Report Generation Agent
│
├── agents
│   ├── base_agent.py
│   ├── query_agent.py
│   ├── analysis_agent.py
│   ├── pdf_agent.py
│   └── orchestrator.py
│
├── frontend
│   └── index.html
│
├── pdf_outputs
│
├── streamlit_app.py
├── main.py
├── start_server.py
├── create_database.py
├── view_relationships.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

### 1️⃣ Clone the repository

```
git clone https://github.com/Venkat2025/Report-Generation-Agent.git
cd Report-Generation-Agent
```

---

### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Install Ollama

Download from:

https://ollama.com

Verify installation:

```
ollama --version
```

---

### 4️⃣ Pull Llama3 model

```
ollama pull llama3
```

---

### 5️⃣ Create database

```
python create_database.py
```

This creates:

```
retail_banking.db
```

---

# ▶️ Running the System

## Start Backend Server

```
python start_server.py
```

Server runs at:

```
http://localhost:8000
```

API documentation:

```
http://localhost:8000/docs
```

---

# 🌐 User Interfaces

The system supports **two frontends**.

---

## 1️⃣ Streamlit Dashboard (Recommended)

Run:

```
streamlit run streamlit_app.py
```

Open:

```
http://localhost:8501
```

Features:
- Ask questions
- View AI generated summaries
- Download PDF reports
- Query history

---

## 2️⃣ HTML Web Interface

Start backend then open:

```
frontend/index.html
```

This simple interface allows users to:

- Ask database questions
- Generate reports
- Download PDFs

---

# 💬 Example Questions

Try asking:

```
Show top 5 customers with highest account balance
```

```
Show transaction history for customer 1
```

```
Show accounts with highest balances
```

```
Show total transactions by account
```

```
Show customers with multiple accounts
```

---

# 📄 Generated Report Includes

Each query automatically produces a **PDF report containing**:

- Question asked
- Executive summary
- Detailed analysis
- SQL query executed
- Query results table
- Data visualization

---

# 🛠 Technologies Used

| Technology | Purpose |
|-------------|--------|
| Python | Core programming |
| FastAPI | Backend API |
| LangChain | LLM integration |
| LangGraph | Agent workflow |
| Ollama | Local LLM runtime |
| Llama3 | Language model |
| SQLite | Database |
| ReportLab | PDF generation |
| Streamlit | Dashboard UI |
| HTML / CSS  | Web frontend |

---

# 📊 Example Workflow

```
User Question
      │
      ▼
QueryAgent
      │
      ▼
Database Query
      │
      ▼
AnalysisAgent
      │
      ▼
PDFAgent
      │
      ▼
PDF Report Generated
```

---

# 📌 Future Improvements

- Agent workflow visualization
- Query history storage
- Automatic SQL correction
- Advanced data visualizations
- Multi-database support
- Authentication system

---

# 👨‍💻 Author

**P. Venkata Rakesh**

Final Year Computer Science Engineering Project

---

# 📜 License

This project is developed for **educational and research purposes**.
# 🧠 RepoTutor

<h1 align="center">🚀 RepoTutor — Your AI-Powered Coding Companion</h1>

<p align="center">
  <b>Understand Code. Find Bugs. Learn Smarter.</b>
  <br>
  An intelligent coding assistant powered by LLMs, RAG, and AI agents.
</p>

<p align="center">
  <a href="https://repotutor-kpyfyrcwmmwzez534vfvye.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_Live_Demo-Visit_RepoTutor-FF4B4B?style=for-the-badge" alt="Live Demo">
  </a>
  <a href="https://github.com/shaktikumarsuraj/repotutor">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" alt="GitHub">
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square" alt="LangChain">
  <img src="https://img.shields.io/badge/LangGraph-AI%20Agents-purple?style=flat-square" alt="LangGraph">
  <img src="https://img.shields.io/badge/OpenAI-API-412991?style=flat-square&logo=openai&logoColor=white" alt="OpenAI">
  <img src="https://img.shields.io/badge/ChromaDB-Vector%20Database-orange?style=flat-square" alt="ChromaDB">
</p>

---

## 🌟 What is RepoTutor?

**RepoTutor** is an AI-powered coding assistant designed to help developers review code, identify bugs, understand complexity, and explore technical concepts through a conversational interface.

Built using Python, Streamlit, LangChain, and LangGraph, RepoTutor combines AI reasoning with Retrieval-Augmented Generation (RAG) to provide context-aware assistance.

Whether you're debugging a function, reviewing code, or exploring a programming concept — RepoTutor is here to help!

---

## ✨ Key Features

<table>
<tr>
<td width="50%">

<h3>🔍 Intelligent Code Review</h3>

- 🐛 Bug and edge-case detection
- 🔐 Security issue identification
- ⚡ Performance analysis
- 📊 Time and space complexity
- 🛠️ Actionable fix suggestions

</td>
<td width="50%">

<h3>🧠 Knowledge-Based Answers</h3>

- 📚 Retrieval-Augmented Generation
- 🔎 Vector similarity search
- 🎯 Context-aware responses
- 🌐 Web search fallback
- 💬 Conversational interaction

</td>
</tr>
<tr>
<td width="50%">

<h3>🤖 AI Agent Workflow</h3>

- LangGraph-powered orchestration
- Tool-based task routing
- Parallel code analysis
- Structured review generation

</td>
<td width="50%">

<h3>💻 Interactive Experience</h3>

- Streamlit chat interface
- Easy code input
- Conversational sessions
- Technical assistance

</td>
</tr>
</table>

---

## 🏗️ How It Works

RepoTutor uses a tool-based AI agent architecture powered by LangGraph.

```mermaid
flowchart TD
    A["👤 User Input"] --> B["🖥️ Streamlit Interface"]
    B --> C["🤖 LangGraph Agent"]
    C --> D{"⚙️ Tool Selection"}

    D --> E["🔍 Code Review"]
    D --> F["📚 Knowledge Search"]

    E --> G["🐛 Bug Detection"]
    E --> H["⚡ Complexity Analysis"]
    E --> I["🧠 Context Retrieval"]

    F --> J["🗄️ ChromaDB"]
    J --> K{"Relevant Context?"}

    K -->|Yes| L["💡 Generate Answer"]
    K -->|No| M["🌐 DuckDuckGo Search"]
    M --> L

    G --> N["📋 Final Review"]
    H --> N
    I --> N

    N --> O["✅ Response"]
    L --> O
```

---

## 🛠️ Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,git,github,vscode" alt="Developer tools">
</p>

| Technology | Purpose |
|:---|:---|
| 🐍 Python | Core programming language |
| 🎈 Streamlit | Interactive web interface |
| 🔗 LangChain | LLM integration and orchestration |
| 🕸️ LangGraph | Agent workflow management |
| 🤖 OpenAI API | Language model inference |
| 🤗 Hugging Face | Embedding models |
| 🗄️ ChromaDB | Vector database |
| 🔎 Sentence Transformers | Text embeddings |
| 🌐 DuckDuckGo | Web search fallback |

---

## 📂 Project Structure

```text
RepoTutor/
│
├── app.py
├── requirements.txt
│
├── src/
│   ├── agent_graph.py
│   ├── code_reviewer.py
│   ├── crag_chain.py
│   ├── config.py
│   └── ingestion.py
│
├── data/
├── vectorstore/
└── README.md
```

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/shaktikumarsuraj/repotutor.git
cd repotutor
```

### 2️⃣ Create a Virtual Environment

**Windows**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure API Key

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

Keep your API key private. Never commit your `.env` file to GitHub.

For Streamlit Community Cloud, configure the key using Streamlit Secrets.

### 5️⃣ Run the Application

```bash
streamlit run app.py
```

🎉 That's it! RepoTutor should now be running locally.

---

## 🧪 What Can You Do With RepoTutor?

| Use Case | Example |
|:---|:---|
| 🐛 Debugging | Find bugs in my Python code |
| 🔐 Security | Identify SQL injection vulnerabilities |
| ⚡ Optimization | Analyze time and space complexity |
| 📚 Learning | Explain how this algorithm works |
| 🔎 Codebase Q&A | Answer questions using project context |

---

## 🔮 What's Next?

- [ ] 📁 Multi-file code review
- [ ] 🐙 GitHub repository integration
- [ ] 🌍 Multi-language support
- [ ] 📈 Code-review benchmarking
- [ ] 💰 API usage and cost dashboard
- [ ] 📊 More detailed review reports

---

## 👨‍💻 Meet the Developer

<p align="center">
  <b>Shakti Kumar Suraj</b>
  <br>
  B.Tech Computer Science & Engineering
  <br>
  IIIT Ranchi
  <br><br>
  <a href="https://github.com/shaktikumarsuraj">
    <img src="https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github" alt="GitHub">
  </a>
  <a href="https://www.linkedin.com/in/shakti-kumar-suraj-b5137a2b4/">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn">
  </a>
</p>

---

<p align="center">
  ⭐ <b>If RepoTutor helps you, consider giving this repository a star!</b>
  <br><br>
  <i>Built with ❤️, Python, and a passion for making coding smarter.</i>
</p>

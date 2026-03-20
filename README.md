# 🛡️ HoneySentinel OS

**Stateful, Policy-Driven AI Security Orchestration Framework**

Built for the **Microsoft AI Unlocked Hackathon**, HoneySentinel OS moves beyond linear "AI wrappers" to deliver a true multi-agent VAPT (Vulnerability Assessment and Penetration Testing) framework. It ingests enterprise security policies, deploys parallel AI specialists to analyze code, and leverages a Human-in-the-Loop (HITL) interface to resolve complex business logic.

---

## 🚀 The Enterprise Difference: Framework vs. Scanner

Traditional AI scanners operate on a blind, linear pipeline (Prompt -> Output). HoneySentinel OS utilizes a **ReAct (Reason + Act) Agentic Loop**:
1. **Think:** Analyze the target against the company's specific `policy.yaml`.
2. **Act:** Trigger dynamic, simulated tools (AST parsing, dependency checking).
3. **Observe:** Read the tool outputs and update agent memory.
4. **Resolve:** If proprietary logic is encountered, pause execution and query the human developer.

---

## 🧠 Core Architecture (Directed Acyclic Graph)

| Phase | Agent Role | Function |
| :--- | :--- | :--- |
| **Phase 1** | **Context Orchestrator** | Ingests the target codebase and `default_policy.yaml`. Plans the parallel attack strategy. |
| **Phase 2** | **Parallel Specialists** | Runs concurrently via `asyncio` to slash latency. Includes independent agents for *Data Flow*, *Business Logic*, and *Infrastructure*. |
| **Phase 3** | **Interactive Resolver** | The state machine. Pauses the automated scan when unknown custom logic is found, prompting the user for context via the Streamlit UI. |
| **Phase 4** | **Remediation Architect** | Synthesizes tool outputs, policy violations, and human context into a highly technical, actionable Azure security report. |

---

## ☁️ Azure Cloud Native Architecture

HoneySentinel OS is built to scale within the Microsoft ecosystem:
* **Azure OpenAI (GPT-4o):** Powers the core reasoning and tool-selection loops.
* **Azure App Service:** Target deployment environment for the Mission Control dashboard.
* **Azure Blob Storage:** Secure, immutable storage for generated compliance and remediation reports.
* *(Planned)* **Azure Cosmos DB:** To maintain complex agent state memory during HITL pauses.

---

## 📂 System Blueprint

```text
honeysentinel-os/
├── core/
│   ├── orchestrator.py     # Central DAG and state machine
│   └── azure_client.py     # Secured Azure OpenAI API handlers
├── agents/
│   ├── specialist_a.py     # Data Flow & Injection Tracker
│   ├── specialist_b.py     # Business Logic & Auth Auditor
│   └── specialist_c.py     # Infrastructure & Secrets Reviewer
├── tools/
│   └── mock_scanners.py    # Simulated tools (AST, Regex, DepCheck)
├── policies/
│   └── default_policy.yaml # Enterprise configuration ruleset
├── app.py                  # Streamlit Mission Control & Live Audit UI
└── requirements.txt        # System dependencies
```

---

## 📦 Quick Start Guide

### 1. Clone & Setup
```bash
git clone [https://github.com/your-username/honeysentinel-os.git](https://github.com/your-username/honeysentinel-os.git)
cd honeysentinel-os
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Environment Configuration
Rename `.env.example` to `.env` and add your Azure credentials:
```env
AZURE_OPENAI_API_KEY="your_api_key"
AZURE_OPENAI_ENDPOINT="[https://your-resource.openai.azure.com/](https://your-resource.openai.azure.com/)"
AZURE_OPENAI_DEPLOYMENT="gpt-4o"
AZURE_STORAGE_CONNECTION_STRING="your_blob_connection"
```

### 3. Launch Mission Control
```bash
streamlit run app.py
```

---

## 👨‍💻 Author
**Priyanshu Agarwal**
*IIT Madras – BS in Data Science*

---
*HoneySentinel OS: Think like a Pen Tester. Execute like a Machine.*
```
honeysentinel/
│
├── app/                         # UI Layer (Streamlit)
│   ├── main.py                  # Entry point
│   ├── components/              # UI components (agent cards, panels)
│   │   ├── agent_card.py
│   │   ├── orchestrator_log.py
│   │   ├── input_panel.py
│   │   └── report_view.py
│   │
│   └── state.py                 # UI session state management
│
├── core/                        # Brain of system
│   ├── orchestrator.py          # Central planner
│   ├── memory.py                # Shared memory store
│   ├── agent_base.py            # Base agent class (VERY IMPORTANT)
│   └── agent_registry.py        # Register & manage agents
│
├── agents/                      # All agents (independent units)
│   ├── ingestion_agent.py
│   ├── code_agent.py
│   ├── vulnerability_agent.py
│   ├── dependency_agent.py
│   ├── exploit_agent.py
│   ├── context_agent.py
│   └── report_agent.py
│
├── tools/                       # Deterministic tools (NO AI logic)
│   ├── ast_parser.py
│   ├── regex_scanner.py
│   ├── dependency_checker.py
│   ├── repo_cloner.py
│   ├── zip_extractor.py
│   └── file_loader.py
│
├── prompts/                     # All LLM prompts (clean separation)
│   ├── code_agent_prompt.txt
│   ├── vulnerability_agent_prompt.txt
│   ├── exploit_agent_prompt.txt
│   └── context_agent_prompt.txt
│
├── config/                      # Configurable system behavior
│   ├── default.yaml
│   └── org_policy_example.yaml
│
├── utils/                       # Helper functions
│   ├── llm.py                   # Azure OpenAI wrapper
│   ├── logger.py                # Logging for UI + debug
│   └── helpers.py
│
├── data/                        # Temporary runtime data
│   ├── repos/
│   ├── uploads/
│   └── outputs/
│
├── requirements.txt
├── .env
└── README.md






# Azure OpenAI
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_DEPLOYMENT=gpt-4o

# Azure Blob
AZURE_STORAGE_CONNECTION_STRING=
AZURE_CONTAINER_NAME=honeysentinel

# Azure AI Search (optional but powerful)
AZURE_SEARCH_ENDPOINT=
AZURE_SEARCH_KEY=
AZURE_SEARCH_INDEX_NAME=

# Azure Functions (optional)
AZURE_FUNCTION_URL=
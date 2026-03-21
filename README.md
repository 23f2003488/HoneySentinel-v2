honeysentinel/

├── app/
│   └── main.py                # ONLY UI + trigger

├── core/
│   ├── orchestrator.py       # brain (start here)
│   ├── memory.py
│   └── agent_base.py

├── agents/
│   ├── ingestion.py
│   ├── code.py
│   ├── vuln.py
│   ├── dependency.py
│   ├── context.py
│   ├── exploit.py
│   └── report.py

├── tools/
│   ├── repo.py
│   ├── parser.py
│   ├── scanner.py
│   └── deps.py

├── utils/
│   ├── llm.py
│   └── logger.py

├── config/
│   └── default.yaml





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
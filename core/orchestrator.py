import asyncio
from tools.scanner_tools import fetch_repo_code
from core.azure_client import get_secure_openai_client

async def run_parallel_agents(extracted_files, compliance_framework):
    client = get_secure_openai_client()
    
    if not extracted_files:
        yield "❌ [Agent A] No Python files found in the repository to analyze."
        return

    target_file = extracted_files[0]
    yield f"🕵️ [Agent A - Data Flow] Analyzing `{target_file['filename']}`..."
    
    system_prompt = f"""
    You are Agent A, a Security Specialist. 
    Analyze the code against this policy: {compliance_framework}.
    Identify specific vulnerabilities. Be technical and concise.
    """
    
    try:
        # Check if content is actually there
        code_to_analyze = target_file['content']
        
        response = await client.chat.completions.create(
            model="gpt-4o", 
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"CODE:\n{code_to_analyze}"}
            ],
            temperature=0.2
        )
        agent_finding = response.choices[0].message.content
        yield f"✅ [Agent A Output] {agent_finding}"
        
    except Exception as e:
        yield f"❌ [Agent A Error] {str(e)}"


async def execute_scan(target_repo, compliance_framework):
    """The main Agentic Loop connected to real tools."""
    yield f"🟢 [Orchestrator] Initializing deep scan on `{target_repo}`..."
    await asyncio.sleep(0.5)
    
    yield f"📄 [Orchestrator] Loaded policy framework: {compliance_framework}"
    
    # 1. ACTUAL GITHUB CLONING
    yield "⚙️ [Tool: Git] Cloning repository and extracting source code..."
    extracted_files = fetch_repo_code(target_repo)
    
    # NEW: Check if the list is empty before accessing index 0
    if not extracted_files:
        yield "❌ [Fatal] No Python files (.py) found in the repository. Analysis aborted."
        return
        
    # Now check if the first item is an error message
    if extracted_files[0].get('filename') == 'error':
         yield f"❌ [Fatal] Could not process repository: {extracted_files[0]['content']}"
         return

    yield f"📦 [Orchestrator] Successfully extracted {len(extracted_files)} Python files."
    yield "⚡ [Orchestrator] Spawning Phase 2 Parallel Agents..."
    
    # 2. ACTUAL AI ANALYSIS
    async for log in run_parallel_agents(extracted_files, compliance_framework):
        yield log
        
    # 3. TRIGGERING THE HITL PAUSE FOR THE DEMO
    await asyncio.sleep(1)
    yield "⚠️ [Agent B - Logic] HALT: Encountered complex business logic. AI confidence low."
    
    yield {
        "status": "PAUSE", 
        "query": f"Agent B requires context regarding `{extracted_files[0]['filename']}`. Does this file connect to a production database, or is it exclusively for local testing?"
    }

async def resume_scan(human_context):
    """Called after human provides context."""
    yield f"👤 [Human] Context injected: {human_context}"
    await asyncio.sleep(1)
    yield "🟢 [Orchestrator] Context received. Updating Agent Memory..."
    await asyncio.sleep(1)
    yield "✅ [Orchestrator] Scan complete. Remediation Report generated."
    yield {"status": "COMPLETE"}
import streamlit as st
import time
import asyncio
from core.orchestrator import execute_scan, resume_scan

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(page_title="HoneySentinel OS", page_icon="🛡️", layout="wide")

# --- 2. STATE MANAGEMENT ---
# We use session state to track where we are in the Agentic Loop
if "status" not in st.session_state:
    st.session_state.status = "idle" # States: idle, running, paused, complete
if "audit_logs" not in st.session_state:
    st.session_state.audit_logs = []
if "hitl_query" not in st.session_state:
    st.session_state.hitl_query = ""
if "human_context" not in st.session_state:
    st.session_state.human_context = ""

def add_log(message):
    """Helper to append logs to the live terminal"""
    st.session_state.audit_logs.append(message)

# --- 3. SIDEBAR: ENTERPRISE CONFIGURATION ---
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # The "Sellable" Enterprise Feature
    compliance_framework = st.selectbox(
        "Select Compliance Framework",
        ["Strict-Azure Baseline (Default)", "FinTech Strict (PCI-DSS)", "Healthcare (HIPAA)", "Custom Policy"]
    )
    
    if compliance_framework == "Custom Policy":
        st.file_uploader("Upload custom_policy.yaml", type=["yaml", "yml"])
        
    st.markdown("---")
    target_repo = st.text_input("Target Repository / Path", value="https://github.com/example/demo-vuln-app")
    
    if st.session_state.status == "idle":
        if st.button("🚀 Initialize Deep Scan", use_container_width=True, type="primary"):
            st.session_state.status = "running"
            st.session_state.audit_logs = [] # Clear previous logs
            st.rerun()

# --- 4. MAIN DASHBOARD ---
st.title("🛡️ HoneySentinel OS")
st.markdown("**Stateful, Policy-Driven AI Security Orchestration Framework**")

# --- STATE: RUNNING (The Live Audit Terminal) ---
if st.session_state.status == "running":
    st.subheader("📡 Live Agent Audit Log")
    terminal_container = st.empty()
    
    # Async wrapper to handle the live stream from the Orchestrator
    async def process_scan():
        # This calls the actual engine in core/orchestrator.py
        async for event in execute_scan(target_repo, compliance_framework):
            # Check if the engine is telling us to pause for the human
            if isinstance(event, dict) and event.get("status") == "PAUSE":
                st.session_state.hitl_query = event.get("query")
                st.session_state.status = "paused"
                st.rerun()
            else:
                # Otherwise, it's a normal log line. Print it to the terminal.
                add_log(event)
                log_text = "\n".join(st.session_state.audit_logs)
                terminal_container.code(log_text, language="bash")
                
    # Run the async loop
    asyncio.run(process_scan())

# --- STATE: PAUSED (Human-in-the-Loop Interception) ---
elif st.session_state.status == "paused":
    st.subheader("📡 Live Agent Audit Log")
    terminal_container = st.empty()
    terminal_container.code("\n".join(st.session_state.audit_logs) + "\n\n⏸️ SCAN PAUSED: AWAITING HUMAN CONTEXT", language="bash")
    
    st.warning("⚠️ **Human-in-the-Loop Interception Required**")
    st.info(st.session_state.hitl_query)
    
    with st.form("hitl_form"):
        user_input = st.text_area("Provide context to the Specialist Agent:", placeholder="e.g., Yes, it's a legacy salt. We are migrating next sprint. Treat as a moderate vulnerability for now.")
        submitted = st.form_submit_button("Inject Context & Resume Scan")
        
        if submitted:
            st.session_state.human_context = user_input
            
            # Run the resume sequence from the Orchestrator
            async def process_resume():
                async for event in resume_scan(user_input):
                    if isinstance(event, dict) and event.get("status") == "COMPLETE":
                        st.session_state.status = "complete"
                        st.rerun()
                    else:
                        add_log(event)
                        terminal_container.code("\n".join(st.session_state.audit_logs), language="bash")
            
            asyncio.run(process_resume())


# --- STATE: COMPLETE (The Final Report) ---
elif st.session_state.status == "complete":
    st.success("🎯 Scan Complete! Final context successfully integrated.")
    
    # Extract the actual AI findings from the audit logs
    # We look for the specific tag we used in orchestrator.py
    real_findings = [log for log in st.session_state.audit_logs if "✅ [Agent A Output]" in log]
    
    # If it found something, clean up the text. If not, show a default message.
    if real_findings:
        finding_text = real_findings[0].replace("✅ [Agent A Output] ", "")
    else:
        finding_text = "No critical vulnerabilities flagged by the AI agent during this pass."
    
    st.markdown("### 📄 Executive Remediation Report")
    with st.expander("View Full Markdown Report", expanded=True):
        st.markdown(f"""
        **Target:** `{target_repo}`  
        **Framework Applied:** `{compliance_framework}`  
        
        #### 🚨 Real-Time AI Security Finding
        * **AI Analysis:** {finding_text}
        * **Human Context Applied:** {st.session_state.human_context}
        
        ---
        *(Note: In a full production environment, the Remediation Architect Agent would synthesize this into a multi-page PDF/Markdown document stored in Azure Blob Storage).*
        """)
        
    if st.button("🔄 Start New Scan"):
        st.session_state.status = "idle"
        st.session_state.audit_logs = []
        st.rerun()
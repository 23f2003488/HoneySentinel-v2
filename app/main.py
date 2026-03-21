import streamlit as st
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.memory import Memory
from core.orchestrator import Orchestrator
from utils.logger import Logger

if "memory" not in st.session_state:
    st.session_state.memory = Memory()

if "logger" not in st.session_state:
    st.session_state.logger = Logger()

memory = st.session_state.memory
logger = st.session_state.logger

def render_tree(tree):
    for key, value in tree.items():
        if isinstance(value, dict):
            with st.expander(f"📁 {key}", expanded=False):
                render_tree(value)
        else:
            st.markdown(f"📄 {key}")

def render_logs(logs):
    current_agent = None

    for log in logs:

        if isinstance(log, str):
            st.markdown(f"🔹 {log}")
            continue

        agent = log.get("agent", "Unknown")
        msg = log.get("message", "")
        typ = log.get("type", "info")

        # 🔥 Add agent section
        if agent != current_agent:
            st.markdown(f"\n### 🤖 {agent}")
            current_agent = agent

        if typ == "thinking":
            st.markdown(f"🧠 {msg}")
        elif typ == "action":
            st.markdown(f"⚙️ {msg}")
        elif typ == "result":
            st.markdown(f"📊 {msg}")
        elif typ == "done":
            st.markdown(f"✅ {msg}")
        else:
            st.markdown(f"🔹 {msg}")


def highlight_risky_files(tree, path=""):
    risky_keywords = ["auth", "login", "password", "token", "api"]

    for key, value in tree.items():
        full_path = f"{path}/{key}"

        is_risky = any(word in key.lower() for word in risky_keywords)

        if isinstance(value, dict):
            icon = "🚨" if is_risky else "📁"

            with st.expander(f"{icon} {key}", expanded=False):
                highlight_risky_files(value, full_path)
        else:
            icon = "🚨" if is_risky else "📄"
            st.markdown(f"{icon} {key}")



st.set_page_config(layout="wide")

# ---------- HEADER ----------
st.markdown("""
# 🛡️ HoneySentinel OS
### Agentic Security Intelligence System
""")
st.markdown("""
<div style="
    padding:10px;
    border-radius:10px;
    background-color:#111827;
    border:1px solid #1f2937;
    display:flex;
    justify-content:space-between;
">
    <span>🟢 System Ready</span>
    <span>⚡ Agents Idle</span>
    <span>🧠 Memory Empty</span>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ---------- MAIN LAYOUT ----------
col1, col2 = st.columns([2, 1])

# ---------- LEFT: INPUT CARD ----------
with col1:
    st.markdown("""
    <div style="
        padding:20px;
        border-radius:12px;
        border:1px solid #1f2937;
        background-color:#0f172a;
    ">
    """, unsafe_allow_html=True)

    st.markdown("### 📥 Input")

    input_type = st.radio(
        "Input Type",
        ["GitHub Repository", "Upload ZIP"],
        horizontal=True,
        label_visibility="collapsed"
    )

    if input_type == "GitHub Repository":
        github_url = st.text_input("🔗 GitHub URL", placeholder="https://github.com/user/repo")
    else:
        zip_file = st.file_uploader("📦 Upload ZIP", type=["zip"])

    st.markdown("</div>", unsafe_allow_html=True)

# ---------- BUTTON ----------
st.markdown("---")
st.markdown("<br>", unsafe_allow_html=True)

run = st.button("🚀 Start Analysis", use_container_width=True, type="primary")

# ---------- RIGHT: INFO PANEL ----------
with col2:
    st.markdown("### ⚙️ System Info")

    agent_status = memory.get_agent_status()

    status_lines = ""
    for agent, status in agent_status.items():
        icon = "🟢" if status == "done" else "🟡"
        status_lines += f"- {icon} {agent}: {status}\n"

    st.info(f"""
    🧠 **Agents Active**
    {status_lines if status_lines else "- No agents executed yet"}

    ⚡ **Status**
    - {"Running..." if run else "Ready"}

    🔄 **Pipeline**
    - Input → Structuring → Analysis

    📊 **Confidence**
    - {"Processing..." if run else "0%"}
    """)


# ---------- EXECUTION ----------
if run:
    # reset for new run (important)
    memory.store = {}
    logger.logs = []

    orchestrator = Orchestrator(memory, logger)

    if input_type == "GitHub Repository":
        if not github_url:
            st.error("Please enter a GitHub URL")
            st.stop()
        input_data = {"type": "github", "value": github_url}

    else:
        if not zip_file:
            st.error("Please upload a ZIP file")
            st.stop()
        input_data = {"type": "zip", "value": zip_file}

    with st.spinner("🤖 Agents are working..."):
        result = orchestrator.run(input_data)

    st.success("✅ Ingestion Complete")

    # ---------- RESULTS ----------
    st.success("✅ Analysis Step 1 Complete")

    colA, colB, colC = st.columns([1, 1, 1])

    with colA:
        st.subheader("📂 Repository Structure")

        file_tree = result.get("file_tree")

        if file_tree:
            highlight_risky_files(file_tree)
        else:
            st.warning("No structure found")

    with colB:
        st.subheader("🧠 Agent Thinking")
        render_logs(result["logs"])

    with colC:
        st.subheader("🚨 Vulnerabilities")

        vulns = result.get("vulnerabilities", [])

        if vulns:
            for v in vulns:
                with st.expander(f"🚨 {v['file']}"):
                    st.markdown(f"**Issue:** {v['issue']}")
                    st.markdown(f"**Risk:** {v['risk']}")
                    st.markdown(f"**Fix:** {v['fix']}")
        else:
            st.success("No major vulnerabilities detected")
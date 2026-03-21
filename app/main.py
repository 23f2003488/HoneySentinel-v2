import streamlit as st
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.memory import Memory
from core.orchestrator import Orchestrator
from utils.logger import Logger


def render_tree(tree):
    for key, value in tree.items():
        if isinstance(value, dict):
            with st.expander(f"📁 {key}", expanded=False):
                render_tree(value)
        else:
            st.markdown(f"📄 {key}")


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

    st.info(f"""
    🧠 **Agents Active**
    - Ingestion Agent

    ⚡ **Status**
    - {"Ready" if not run else "Running..."}

    🔄 **Pipeline**
    - Input → Structuring

    📊 **Confidence**
    - {"0%" if not run else "Processing..."}
    """)


# ---------- EXECUTION ----------
if run:
    memory = Memory()
    logger = Logger()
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

    colA, colB = st.columns([1, 1])

    with colA:
        st.subheader("📂 Repository Structure")

        file_tree = result.get("file_tree")

        if file_tree:
            render_tree(file_tree)
        else:
            st.warning("⚠️ File tree not available")

    with colB:
        st.subheader("🧠 Agent Logs")
        for log in result["logs"]:
            st.text(log)
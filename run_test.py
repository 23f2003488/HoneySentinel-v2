from core.memory import SharedMemory
from core.orchestrator import Orchestrator

from agents.ingestion_agent import IngestionAgent
from agents.code_agent import CodeAgent

from tools.file_loader import load_python_files
from utils.llm import call_llm

from agents.vulnerability_agent import VulnerabilityAgent
from tools.regex_scanner import scan_for_vulnerabilities
from agents.exploit_agent import ExploitAgent
from agents.context_agent import ContextAgent
from agents.report_agent import ReportAgent

memory = SharedMemory()

tools = {
    "load_files": lambda: load_python_files("data/repos"),
    "regex_scan": lambda: scan_for_vulnerabilities(memory.get("files") or [])
}

agents = {
    "ingestion": IngestionAgent("IngestionAgent", memory, tools, call_llm),
    "code": CodeAgent("CodeAgent", memory, tools, call_llm),
    "vulnerability" : VulnerabilityAgent("VulnerabilityAgent",memory,tools,call_llm),
    "exploit" : ExploitAgent("ExploitAgent",memory,tools,call_llm),
    "context" : ContextAgent("ContextAgent",memory,tools,call_llm),
    "report" : ReportAgent("ReportAgent",memory,tools,call_llm)
}

orchestrator = Orchestrator(memory, agents)

logs = orchestrator.run()

for log in logs:
    print(f"[{log['agent']}] {log['step']} → {log['content']}")
from agents.ingestion import IngestionAgent
from agents.code import CodeAgent
from agents.vuln import VulnerabilityAgent

class Orchestrator:

    def __init__(self, memory, logger):
        self.memory = memory
        self.logger = logger

    def run(self, input_data):
        ingestion = IngestionAgent(self.memory, self.logger)
        ingestion.run(input_data)

        code_agent = CodeAgent(self.memory, self.logger)
        code_agent.run()

        self.logger.log("Orchestrator", "Starting VulnerabilityAgent")

        vuln_agent = VulnerabilityAgent(self.memory, self.logger)
        vuln_agent.run()

        self.logger.log("Orchestrator", "VulnerabilityAgent finished")

        self.logger.log("Orchestrator", "CodeAgent finished")

        return {
            "repo_path": self.memory.get("repo_path"),
            "file_tree": self.memory.get("file_tree"),
            "vulnerabilities": self.memory.get("vulnerabilities"),
            "logs": self.logger.get_logs()
        }
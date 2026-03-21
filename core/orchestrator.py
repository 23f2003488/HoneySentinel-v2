from agents.ingestion import IngestionAgent
from agents.code import CodeAgent

class Orchestrator:

    def __init__(self, memory, logger):
        self.memory = memory
        self.logger = logger

    def run(self, input_data):
        ingestion = IngestionAgent(self.memory, self.logger)
        ingestion.run(input_data)

        code_agent = CodeAgent(self.memory, self.logger)
        code_agent.run()
        self.logger.log("Orchestrator", "CodeAgent finished")

        return {
            "repo_path": self.memory.get("repo_path"),
            "file_tree": self.memory.get("file_tree"),
            "logs": self.logger.get_logs()
        }
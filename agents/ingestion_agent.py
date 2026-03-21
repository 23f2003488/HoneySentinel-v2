from core.agent_base import BaseAgent

class IngestionAgent(BaseAgent):

    def think(self):
        return "Loading and preparing files for analysis"

    def act(self):
        return "Loading Python files", self.tools["load_files"]

    def observe(self, result):
        self.memory.update("files", result)

    def evaluate(self):
        return True
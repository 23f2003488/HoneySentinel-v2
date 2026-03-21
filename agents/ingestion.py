from core.agent_base import BaseAgent
from tools.repo import clone_repo
from tools.zip import extract_zip

class IngestionAgent(BaseAgent):

    def __init__(self, memory, logger):
        super().__init__("IngestionAgent", memory, logger)
        self.done = False

    def think(self, input_data):
        return "Determine input type"

    def decide(self, thought):
        return "process_input"

    def act(self, action, input_data):
        if input_data["type"] == "github":
            path = clone_repo(input_data["value"])
        elif input_data["type"] == "zip":
            path = extract_zip(input_data["value"])
        else:
            return "Invalid input"

        self.done = True
        return path

    def update_memory(self, result):
        self.memory.set("repo_path", result)
        self.memory.set(self.name, result)

    def goal_reached(self):
        return self.done
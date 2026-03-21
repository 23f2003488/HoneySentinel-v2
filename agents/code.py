from core.agent_base import BaseAgent
from tools.file_tree import build_tree

class CodeAgent(BaseAgent):

    def __init__(self, memory, logger):
        super().__init__("CodeAgent", memory, logger)
        self.done = False

    def think(self, input_data):
        return "Need to understand repository structure"

    def decide(self, thought):
        return "scan_files"

    def act(self, action, input_data):
        repo_path = self.memory.get("repo_path")
        tree = build_tree(repo_path)
        self.done = True
        return tree

    def update_memory(self, result):
        self.logger.log(self.name, "Saving file tree to memory")
        self.memory.set("file_tree", result)
        self.memory.set(self.name, result)
        
    def goal_reached(self):
        return self.done
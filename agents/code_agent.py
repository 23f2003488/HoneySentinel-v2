from core.agent_base import BaseAgent

class CodeAgent(BaseAgent):

    def think(self):
        files = self.memory.get("files")
        return f"Analyzing {len(files)} files for structure"

    def act(self):
        files = self.memory.get("files")

        def tool():
            summary = []
            for f in files:
                summary.append({
                    "file": f["path"],
                    "length": len(f["content"])
                })
            return summary

        return "Analyzing file structure", tool

    def observe(self, result):
        self.memory.update("code_map", result)

    def evaluate(self):
        return True
class Orchestrator:
    def __init__(self, memory, agents):
        self.memory = memory
        self.agents = agents

    def run(self):
        full_log = []

        for step in ["ingestion", "code", "vulnerability", "exploit", "context", "report"]:
            agent = self.agents[step]
            logs = agent.run()
            full_log.extend(logs)

        return full_log
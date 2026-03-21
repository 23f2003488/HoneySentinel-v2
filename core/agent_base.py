class BaseAgent:
    def __init__(self, name, memory, logger):
        self.name = name
        self.memory = memory
        self.logger = logger

    def run(self, input_data=None):
        self.memory.update_agent_status(self.name, "running")
        self.logger.log(self.name, "Starting agent loop", "start")

        while not self.goal_reached():
            thought = self.think(input_data)
            self.logger.log(self.name, thought, "thinking")

            action = self.decide(thought)
            self.logger.log(self.name, f"Action: {action}", "action")

            result = self.act(action, input_data)
            self.logger.log(self.name, "Action executed", "result")

            self.update_memory(result)

        self.memory.update_agent_status(self.name, "done")
        self.logger.log(self.name, "Goal reached", "done")

        return self.memory.get(self.name)

    # To override
    def think(self, input_data): pass
    def decide(self, thought): pass
    def act(self, action, input_data): pass
    def update_memory(self, result): pass
    def goal_reached(self): return False
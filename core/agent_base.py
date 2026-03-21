class BaseAgent:
    def __init__(self, name, memory, logger):
        self.name = name
        self.memory = memory
        self.logger = logger

    def run(self, input_data=None):
        self.logger.log(self.name, "Starting agent loop")

        while not self.goal_reached():
            thought = self.think(input_data)
            self.logger.log(self.name, f"Thinking: {thought}")

            action = self.decide(thought)
            self.logger.log(self.name, f"Action: {action}")

            result = self.act(action, input_data)
            self.logger.log(self.name, f"Result: {result}")

            self.update_memory(result)

        self.logger.log(self.name, "Goal reached")
        return self.memory.get(self.name)

    # To override
    def think(self, input_data): pass
    def decide(self, thought): pass
    def act(self, action, input_data): pass
    def update_memory(self, result): pass
    def goal_reached(self): return False
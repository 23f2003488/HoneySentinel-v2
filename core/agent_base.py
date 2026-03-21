class BaseAgent:
    def __init__(self, name, memory, tools, llm):
        self.name = name
        self.memory = memory
        self.tools = tools
        self.llm = llm
        self.local_state = {}
        self.goal_reached = False
        self.logs = []

    def log(self, step, content):
        self.logs.append({
            "agent": self.name,
            "step": step,
            "content": content
        })

    def think(self):
        raise NotImplementedError

    def act(self):
        return None, None

    def observe(self, result):
        pass

    def evaluate(self):
        return True

    def run(self):
        self.logs = []
        self.goal_reached = False

        while not self.goal_reached:
            thought = self.think()
            self.log("think", thought)

            action, tool = self.act()
            if action:
                self.log("action", action)

            result = None
            if tool:
                try:
                    result = tool()
                except Exception as e:
                    result = f"Tool error: {str(e)}"

                self.log("result", result)

            self.observe(result)

            self.goal_reached = self.evaluate()

        return self.logs
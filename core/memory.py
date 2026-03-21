class Memory:
    def __init__(self):
        self.store = {}

    def set(self, key, value):
        self.store[key] = value

    def get(self, key):
        return self.store.get(key)

    def all(self):
        return self.store
    
    def update_agent_status(self, agent, status):
        if "agent_status" not in self.store:
            self.store["agent_status"] = {}
        self.store["agent_status"][agent] = status

    def get_agent_status(self):
        return self.store.get("agent_status", {})
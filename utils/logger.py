class Logger:
    def __init__(self):
        self.logs = []

    def log(self, agent, message, type="info"):
        self.logs.append({
            "agent": agent,
            "message": message,
            "type": type
        })

    def get_logs(self):
        return self.logs
class Logger:
    def __init__(self):
        self.logs = []

    def log(self, agent, message):
        self.logs.append(f"[{agent}] {message}")

    def get_logs(self):
        return self.logs
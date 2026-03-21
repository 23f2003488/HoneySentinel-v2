class SharedMemory:
    def __init__(self):
        self.data = {
            "files": [],
            "code_map": {},
            "vulnerabilities": [],
            "validated": [],
            "context": {}
        }

    def update(self, key, value):
        self.data[key] = value

    def get(self, key):
        return self.data.get(key)
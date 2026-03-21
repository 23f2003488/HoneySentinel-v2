import os

def load_python_files(directory):
    files = []

    for root, _, filenames in os.walk(directory):
        for file in filenames:
            if file.endswith(".py"):
                path = os.path.join(root, file)
                with open(path, "r", encoding="utf-8") as f:
                    files.append({
                        "path": path,
                        "content": f.read()
                    })

    return files
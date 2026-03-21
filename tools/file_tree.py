IGNORE_FOLDERS = {".git", "__pycache__", ".venv", "venv"}

def build_tree(root_path):
    import os

    tree = {}

    for root, dirs, files in os.walk(root_path):
        dirs[:] = [d for d in dirs if d not in IGNORE_FOLDERS]

        rel_path = os.path.relpath(root, root_path)
        current = tree

        if rel_path != ".":
            for part in rel_path.split(os.sep):
                current = current.setdefault(part, {})

        for d in dirs:
            current[d] = {}

        for f in files:
            current[f] = None

    if len(tree) == 1:
        return list(tree.values())[0]

    return tree
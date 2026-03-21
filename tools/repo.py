import os
import subprocess

def clone_repo(url, path="data/repos"):
    os.makedirs(path, exist_ok=True)
    repo_name = url.split("/")[-1].replace(".git", "")
    repo_path = os.path.join(path, repo_name)

    if not os.path.exists(repo_path):
        subprocess.run(["git", "clone", url, repo_path])

    return repo_path
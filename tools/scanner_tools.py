import os
import tempfile
import time
from git import Repo

def fetch_repo_code(repo_url, max_files=5):
    try:
        # Create a unique temp directory
        temp_dir = tempfile.mkdtemp()
        print(f"Cloning {repo_url} into {temp_dir}...")
        
        # Clone with a small timeout to ensure stability
        repo = Repo.clone_from(repo_url, temp_dir)
        
        # Ensure we are on the active branch
        current_branch = repo.active_branch.name
        print(f"Active Branch: {current_branch}")
        
        # Wait a split second for the OS to index the new files
        time.sleep(0.5)
        
        extracted_files = []
        # Walk through ALL directories, only skipping .git
        for root, dirs, files in os.walk(temp_dir):
            if '.git' in dirs:
                dirs.remove('.git')
            
            for file in files:
                # Be more inclusive with extensions
                if file.endswith(('.py', '.js', '.yaml', '.yml', '.json')):
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read().strip()
                            if content:
                                # Create a relative path so the AI knows where the file lives
                                rel_path = os.path.relpath(file_path, temp_dir)
                                extracted_files.append({
                                    "filename": rel_path,
                                    "content": content
                                })
                    except Exception as e:
                        print(f"Skipping {file}: {e}")
                    
                    if len(extracted_files) >= max_files:
                        return extracted_files
        
        return extracted_files
    except Exception as e:
        print(f"Cloning Error: {e}")
        return [{"filename": "error", "content": str(e)}]
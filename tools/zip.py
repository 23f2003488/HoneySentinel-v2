import zipfile
import os

def extract_zip(zip_file, path="data/uploads"):
    os.makedirs(path, exist_ok=True)
    extract_path = os.path.join(path, zip_file.name)

    with zipfile.ZipFile(zip_file, 'r') as zip_ref:
        zip_ref.extractall(extract_path)

    return extract_path
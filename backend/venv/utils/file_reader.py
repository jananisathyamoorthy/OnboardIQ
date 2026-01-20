import os

def read_project_files(base_path, max_files=20):
    summary = []
    count = 0

    for root, _, files in os.walk(base_path):
        if "venv" in root or "__pycache__" in root:
            continue

        for file in files:
            if file.endswith((".py", ".js", ".ts")):
                file_path = os.path.join(root, file)
                summary.append(file_path)
                count += 1

                if count >= max_files:
                    return summary

    return summary

from pathlib import Path

IGNORE_DIRS = {
    ".git","node_modules","venv",".venv","dist","build","target",
    "__pycache__", ".pytest_cache", ".mypy_cache"
}

IMPORTANT_FILES = {
    "README.md","readme.md","pyproject.toml","requirements.txt","setup.py",
    "package.json","Dockerfile","docker-compose.yml","docker-compose.yaml"
}

def scan_repo(repo_path: Path, max_files: int = 900) -> dict:
    files = []
    for p in repo_path.rglob("*"):
        if any(part in IGNORE_DIRS for part in p.parts):
            continue
        if p.is_file():
            files.append(p)
        if len(files) >= max_files:
            break

    file_list = [str(f.relative_to(repo_path)) for f in files]

    important_files = {}
    for f in files:
        rel = str(f.relative_to(repo_path))
        if f.name in IMPORTANT_FILES or rel.startswith(".github/workflows"):
            try:
                important_files[rel] = f.read_text(errors="ignore")[:8000]
            except Exception:
                pass

    stack = detect_stack(file_list, important_files)
    return {"file_list": file_list, "important_files": important_files, "stack": stack}

def detect_stack(file_list: list[str], important: dict) -> dict:
    blob = " ".join(important.values()).lower()
    return {
        "python": any(x.endswith(".py") for x in file_list),
        "fastapi": "fastapi" in blob,
        "flask": "flask" in blob,
        "docker": any("Dockerfile" in x or "docker-compose" in x for x in file_list),
        "airflow": any(x.startswith("dags/") for x in file_list),
    }

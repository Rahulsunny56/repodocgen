import tempfile
import subprocess
from pathlib import Path

def clone_repo(repo_url: str, branch: str = "main") -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="repodocgen_"))
    repo_dir = tmp / "repo"
    cmd = ["git", "clone", "--depth", "1", "--branch", branch, repo_url, str(repo_dir)]
    subprocess.run(cmd, check=True)
    return repo_dir

import os
import re
import time
from pathlib import Path
from urllib.parse import urlparse

import typer
from rich import print
from rich.prompt import Prompt
from dotenv import load_dotenv

from repodocgen.git_utils import clone_repo
from repodocgen.scan import scan_repo
from repodocgen.llm import build_doc_spec, generate_pages
from repodocgen.writers import write_mkdocs_site

app = typer.Typer(
    help="Generate MkDocs documentation for any GitHub repo",
    invoke_without_command=True,
)

def _sanitize(name: str) -> str:
    return re.sub(r"[^a-zA-Z0-9._-]+", "-", name).strip("-") or "repo"

def _repo_name_from_url(repo_url: str) -> str:
    # Supports: https://github.com/user/repo or git@github.com:user/repo.git
    if repo_url.startswith("git@"):
        # git@github.com:user/repo.git
        parts = repo_url.split(":")[-1].replace(".git", "").strip("/").split("/")
        return parts[-1] if parts else "repo"

    path = urlparse(repo_url).path.strip("/")
    parts = path.split("/") if path else []
    return parts[-1] if parts else "repo"

def _default_out_dir(repo_url: str) -> Path:
    repo = _sanitize(_repo_name_from_url(repo_url))
    ts = time.strftime("%Y%m%d-%H%M%S")
    return Path(f"./mkdocs-{repo}-{ts}")

@app.callback()
def main(
    repo_url: str = typer.Argument(None, help="GitHub repo URL (optional)"),
    out: str = typer.Option(None, "--out", "-o", help="Output folder (optional)"),
    branch: str = typer.Option("main", "--branch", "-b", help="Git branch (optional)"),
    force: bool = typer.Option(False, "--force", help="Overwrite output folder if it exists"),
):
    load_dotenv()

    # Ask for URL if not provided
    if not repo_url:
        repo_url = Prompt.ask("Enter GitHub repository URL").strip()

    # Check API key
    if not os.getenv("OPENAI_API_KEY"):
        print("[red]Missing OPENAI_API_KEY.[/red] Put it in .env or export it.")
        raise typer.Exit(code=1)

    # Decide output directory
    out_dir = Path(out).resolve() if out else _default_out_dir(repo_url).resolve()

    # Prevent accidental nested/old doc reuse
    if out_dir.exists() and any(out_dir.iterdir()) and not force:
        print(f"[red]Output folder already exists and is not empty:[/red] {out_dir}")
        print("Use a new folder, or run with [bold]--force[/bold] to overwrite.")
        raise typer.Exit(code=1)

    if force and out_dir.exists():
        # Remove existing contents safely
        for item in out_dir.iterdir():
            if item.is_dir():
                import shutil
                shutil.rmtree(item)
            else:
                item.unlink()

    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"[cyan]Output folder:[/cyan] {out_dir}")
    print(f"[cyan]Cloning:[/cyan] {repo_url}")
    repo_path = clone_repo(repo_url, branch=branch)

    print("[cyan]Scanning repository...[/cyan]")
    repo_map = scan_repo(repo_path)

    print("[cyan]Creating documentation plan...[/cyan]")
    doc_spec = build_doc_spec(repo_map)

    print("[cyan]Generating pages...[/cyan]")
    pages = generate_pages(repo_map, doc_spec)

    print("[cyan]Writing MkDocs site...[/cyan]")
    write_mkdocs_site(out_dir, pages, doc_spec)

    print(f"\n✅ [green]Done![/green] MkDocs site generated at: {out_dir}")
    print("Next:")
    print(f"  cd {out_dir}")
    print("  pip install mkdocs-material")
    print("  mkdocs serve")

if __name__ == "__main__":
    app()

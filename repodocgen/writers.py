from pathlib import Path

def write_mkdocs_site(out_dir: Path, pages: dict, doc_spec: dict):
    docs_dir = out_dir / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)

    for slug, md in pages.items():
        (docs_dir / f"{slug}.md").write_text(md, encoding="utf-8")

    (out_dir / "mkdocs.yml").write_text(build_mkdocs_yml(doc_spec), encoding="utf-8")

def build_mkdocs_yml(doc_spec: dict) -> str:
    site_name = doc_spec.get("project_name", "Repository Docs")
    nav_lines = [f'  - {p["title"]}: {p["slug"]}.md' for p in doc_spec.get("pages", [])]

    return f"""site_name: {site_name}
theme:
  name: material
  features:
    - navigation.tabs
    - navigation.sections
    - content.code.copy
markdown_extensions:
  - admonition
  - toc:
      permalink: true
  - pymdownx.superfences
nav:
{chr(10).join(nav_lines)}
"""

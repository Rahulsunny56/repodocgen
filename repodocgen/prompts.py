DOC_SPEC_PROMPT = """
You generate documentation for a GitHub repository.
Return ONLY valid JSON. No extra text.

Input JSON includes:
- file_list: file paths
- important_files: snippets from README/configs
- stack: detected technologies

Output schema:
{
  "project_name": "string",
  "one_liner": "string",
  "pages": [
    {"slug":"index","title":"Overview","must_include":["..."]},
    {"slug":"setup","title":"Setup","must_include":["..."]},
    {"slug":"repo-structure","title":"Repo Structure","must_include":["..."]},
    {"slug":"architecture","title":"Architecture","must_include":["..."]}
  ],
  "mermaid": [
    {"slug":"architecture","type":"flowchart","code":"flowchart LR ..."}
  ]
}

Rules:
- Do NOT invent features not supported by repo info.
- If unknown, write "Not found in repo" and suggest what to add.
"""

PAGE_PROMPT = """
Write a Markdown documentation page.

Page:
- title: {title}
- must_include: {must_include}

Repo context:
- stack: {stack}
- important_files: {important_files}
- file_list sample: {file_list}

Rules:
- Be accurate; if uncertain say "Not found in repo".
- Use headings + bullets.
- Use code blocks for commands.
Return ONLY markdown.
"""

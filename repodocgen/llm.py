import json
import os
from openai import OpenAI
from repodocgen.prompts import DOC_SPEC_PROMPT, PAGE_PROMPT


def get_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in environment.")
    return OpenAI(api_key=api_key)


def build_doc_spec(repo_map: dict) -> dict:
    client = get_client()

    messages = [
        {"role": "system", "content": DOC_SPEC_PROMPT},
        {"role": "user", "content": json.dumps(repo_map)[:120000]},
    ]

    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
        temperature=0.2,
    )

    return json.loads(resp.choices[0].message.content)


def generate_pages(repo_map: dict, doc_spec: dict) -> dict:
    client = get_client()
    pages = {}
    file_list_sample = repo_map["file_list"][:300]

    for p in doc_spec.get("pages", []):
        prompt = PAGE_PROMPT.format(
            title=p["title"],
            must_include=p.get("must_include", []),
            stack=repo_map["stack"],
            important_files=repo_map["important_files"],
            file_list=file_list_sample,
        )

        resp = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )

        pages[p["slug"]] = resp.choices[0].message.content

    for item in doc_spec.get("mermaid", []):
        slug = item.get("slug")
        if slug in pages and item.get("code"):
            pages[slug] += f"\n\n```mermaid\n{item['code']}\n```\n"

    return pages

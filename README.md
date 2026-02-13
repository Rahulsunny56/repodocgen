# RepoDocGen 🚀

- AI-Powered Git Repository Documentation Generator
- RepoDocGen automatically analyzes a Git repository and generates structured documentation (README + docs folder) using OpenAI.
- It helps developers instantly create professional documentation for any project.

# 🔥 What This Project Does

- RepoDocGen
- Scans a Git repository
- Reads source files (Python, SQL, YAML, etc.)
- Understands project structure
- Uses OpenAI to generate:
- README.md
- docs/index.md
- docs/architecture.md
- docs/how-to-run.md
- docs/api.md
- Optionally creates mkdocs.yml for documentation hosting
## This is useful for:
- Data engineering projects
- ML repositories
- ETL pipelines
- Backend services
- Academic projects
- Any GitHub repo needing documentation

## 📁 Project Structure
- repodocgen/
│
- ── generate_repo_docs.py
- ── requirements.txt
- ── README.md
- ── docs/ (auto-generated)

## 💻 How to Run Locally
- 1️⃣ Clone the Repository
- git clone https://github.com/<your-username>/repodocgen.git
- cd repodocgen
- 2️⃣ Create Virtual Environment
- python3 -m venv .venv
- source .venv/bin/activate
- 3️⃣ Install Dependencies
- pip install -r requirements.txt
- 4️⃣ Set OpenAI API Key
- export OPENAI_API_KEY="your_key_here"

## 🧠 How It Works (High-Level)
- Walks through repo file tree
- Filters relevant source files
- Collects structure + content
- Sends structured context to OpenAI
- Generates clean Markdown docs
- Writes output files

## 👨‍💻 Author
- Rahul Uplanchiwar
- MS Information Systems – Business Analytics
- Data Engineer | AI/ML Engineer


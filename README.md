# DataSmith AI – Intelligent Dataset Generation Platform

DataSmith AI is an AI-powered platform that discovers, extracts, analyzes, cleans, structures, and generates datasets from natural-language requirements, prioritizing real-world public data sources with transparent provenance.

---

## Current Project Phase

**Phase 0 (Environment & Baseline Setup)**
- Python `3.15.2` virtual environment (`.venv`) configured
- Initial modular project structure created
- Core dependencies verified and listed in `requirements.txt`
- Local Ollama (`llama3.2:3b`) connectivity and inference verified via `scripts/verify_ollama.py`

---

## Project Structure

```text
MAJOR PROJECT/
├── core/                  # Core AI pipeline & data processing modules
├── api/                   # FastAPI application and route handlers
│   └── routes/
├── frontend/              # React + Tailwind CSS dashboard (upcoming)
├── tests/                 # Unit and integration tests
├── data/                  # Local workspace artifacts and exports (gitignored)
├── scripts/
│   └── verify_ollama.py   # Minimal Ollama health + inference verification script
├── requirements.txt       # Python dependencies
└── README.md
```

---

## Prerequisites

- **Python**: `3.15.2` (`C:\Users\HP\AppData\Local\Python\pythoncore-3.15-64\python.exe`)
- **Ollama**: Installed and running locally at `http://localhost:11434`
- **Ollama Model**: `llama3.2:3b`
- **Node.js & npm**: Installed (for the upcoming React frontend)

---

## Setup Instructions (Windows PowerShell)

1. **Create the virtual environment** (already created in `.venv`):
   ```powershell
   & "C:\Users\HP\AppData\Local\Python\pythoncore-3.15-64\python.exe" -m venv .venv
   ```

2. **Install Python dependencies**:
   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. **Ensure Ollama is running and `llama3.2:3b` is available**:
   ```powershell
   ollama list
   ```
   If `llama3.2:3b` is missing, pull it:
   ```powershell
   ollama pull llama3.2:3b
   ```

---

## Execution & Verification

Run the minimal Ollama verification script to check `http://localhost:11434/api/tags`, verify `llama3.2:3b`, and test prompt generation:

```powershell
.\.venv\Scripts\python.exe scripts\verify_ollama.py
```

You can also pass a custom prompt:

```powershell
.\.venv\Scripts\python.exe scripts\verify_ollama.py "List three common HTTP log fields."
```

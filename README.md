# SecureFlow

SecureFlow is an API security analysis platform for OpenAPI 3.x specifications.

## Prerequisites

- Python 3.11+

## Setup

Create and activate a virtual environment, then install the dependencies:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running the Application

Start the FastAPI development server from the project root:

```bash
uvicorn backend.app.main:app --reload
```

Verify the health endpoint:

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{"status": "ok"}
```

## Running Tests

Run the test suite with `pytest` from the project root:

```bash
pytest
```

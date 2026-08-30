# Historical Candidate Rediscovery
# candidate-recommendation-engine
AI-powered historical candidate rediscovery using RAG, Vector DB, LangGraph, and Llama.

Starter structure for rediscovering historical candidates against newly active job descriptions.

## Structure

- `app/`: API and workflow code
- `data/resumes/`: local resume inputs, ignored by Git
- `data/jds/`: local job descriptions, ignored by Git
- `scripts/`: ingestion and batch jobs
- `tests/`: automated tests

## Run locally

```powershell
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Health check: `http://127.0.0.1:8000/health`

Run tests with:

```powershell
pytest
```

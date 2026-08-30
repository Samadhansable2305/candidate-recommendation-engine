from fastapi import FastAPI

app = FastAPI(title="Historical Candidate Rediscovery")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}

"""FastAPI entrypoint for the SecureLab Agent."""

from fastapi import FastAPI

app = FastAPI(title="SecureLab Agent")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

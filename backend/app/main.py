from fastapi import FastAPI

from app.routers import candidates

app = FastAPI(title="HireIQ API", version="0.1.0")
app.include_router(candidates.router)


@app.get("/health")
def health():
    return {"status": "ok"}
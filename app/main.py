from fastapi import FastAPI

app = FastAPI(
    title="Deployed AI Application",
    description="API backend for a local-first AI application.",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "deployed-ai-application",
    }

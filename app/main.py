from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI(
    title="Deployed AI Application",
    description="API backend for a local-first AI application.",
    version="0.1.0",
)


class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=4000,
        description="The user's message.",
    )


class ChatResponse(BaseModel):
    reply: str


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "deployed-ai-application",
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    message = request.message.strip()

    if not message:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=422,
            detail="Message cannot be empty or contain only whitespace.",
        )

    return ChatResponse(
        reply=f"API received your message: {message}"
    )

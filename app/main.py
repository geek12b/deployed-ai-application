
import logging
import time

import ollama
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from app.ai_service import answer_with_agent


# ---------- Logging ----------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger("deployed_ai_application")


# ---------- API ----------
app = FastAPI(
    title="Deployed AI Application",
    description="API backend for a local-first AI application.",
    version="0.1.0",
)

MODEL_NAME = "qwen3:8b"


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    mode: str = Field(default="chat", pattern="^(chat|agent)$")


class ChatResponse(BaseModel):
    reply: str
    mode: str
    trace: list[dict] = Field(default_factory=list)


# ---------- Request monitoring ----------
@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    start_time = time.perf_counter()
    status_code = 500

    try:
        response = await call_next(request)
        status_code = response.status_code
        return response
    except Exception:
        logger.exception(
            "Unhandled request error | method=%s | path=%s",
            request.method,
            request.url.path,
        )
        raise
    finally:
        duration_ms = (time.perf_counter() - start_time) * 1000

        logger.info(
            "API request | method=%s | path=%s | status=%s | duration_ms=%.2f",
            request.method,
            request.url.path,
            status_code,
            duration_ms,
        )


# ---------- Endpoints ----------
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
        raise HTTPException(
            status_code=422,
            detail="Message cannot be empty or whitespace only.",
        )

    try:
        if request.mode == "agent":
            result = answer_with_agent(message)

            return ChatResponse(
                reply=result["reply"],
                mode="agent",
                trace=result["trace"],
            )

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": message,
                }
            ],
        )

        return ChatResponse(
            reply=response.message.content,
            mode="chat",
        )

    except HTTPException:
        raise

    except Exception as error:
        logger.exception(
            "AI request failed | mode=%s | error_type=%s",
            request.mode,
            type(error).__name__,
        )

        raise HTTPException(
            status_code=502,
            detail=(
                "The AI request failed. Check the backend logs "
                "and verify that Ollama and the requested AI components "
                "are available."
            ),
        ) from error


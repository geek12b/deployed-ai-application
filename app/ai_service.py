import os
import sys
from pathlib import Path

PROJECT2_PATH = Path(
    os.getenv(
        "PROJECT2_PATH",
        str(
            Path.home()
            / "Documents"
            / "MyProjects"
            / "CV"
            / "Second"
        ),
    )
).expanduser().resolve()


def _load_agent():
    if not PROJECT2_PATH.exists():
        raise RuntimeError(
            f"Project 2 directory not found: {PROJECT2_PATH}"
        )

    project_path = str(PROJECT2_PATH)

    if project_path not in sys.path:
        sys.path.insert(0, project_path)

    from src.agent import run_agent

    return run_agent


def answer_with_agent(message: str) -> dict:
    run_agent = _load_agent()
    result = run_agent(
        message,
        return_trace=True,
        verbose=False,
    )

    return {
        "reply": result["answer"],
        "trace": result["trace"],
    }

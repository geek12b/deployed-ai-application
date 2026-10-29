# Nexus AI — Deployed AI Application

A local-first AI application that combines large language model inference, agentic tool orchestration, and scientific research retrieval behind a FastAPI backend with a Streamlit user interface.

## Features

- **Direct Chat:** Run conversations using the local Qwen3 8B model through Ollama.
- **Agent Mode:** Execute multi-step tasks using the existing agent system.
- **Tool Orchestration:** Use calculator and time lookup tools.
- **Research Retrieval:** Retrieve relevant excerpts from an existing scientific paper collection.
- **Execution Traces:** Inspect agent tool activity and returned results.
- **REST API:** Expose AI functionality through validated FastAPI endpoints.
- **Monitoring:** Log API requests, response status codes, processing times, and errors.
- **Containerization:** Run the API and web interface using Docker Compose.

## Architecture

```text
User
 |
 v
Streamlit Frontend (Port 8501)
 |
 v
FastAPI REST API (Port 8000)
 |
 +---- Direct Chat ----> Ollama / Qwen3 8B
 |
 +---- Agent Mode -----> Agent Orchestration
                           |
                           +---- Calculator Tool
                           +---- Time Lookup Tool
                           +---- Research Retrieval
                                      |
                                      v
                                ChromaDB Collection

API logs and agent execution logs are written to local files.
```

The application reuses components from two existing projects:

- **Local RAG system:** Provides the scientific research vector database.
- **Agentic AI system:** Provides the agent and tool-orchestration logic.

These dependencies are mounted into the API container rather than copied into this repository.

## Technology Stack

- Python 3.10
- FastAPI and Uvicorn
- Streamlit
- Ollama and Qwen3 8B
- ChromaDB
- Sentence Transformers
- Pydantic
- Docker and Docker Compose
- Requests

## Prerequisites

This application is designed for a local environment with:

1. Docker Engine and Docker Compose.
2. Ollama installed and running on the host.
3. The `qwen3:8b` model available in Ollama.
4. The existing agent project at `~/Documents/MyProjects/CV/Second`.
5. The existing research database at `~/Documents/MyProjects/CV/First/chroma_db`.
6. The required embedding model cache under `~/.cache/huggingface`.

Start Ollama and download the model if necessary:

```bash
ollama pull qwen3:8b
ollama list
```

The agent and research database paths are configured in `docker-compose.yml`. Update the volume paths if your directories differ.

## Run with Docker Compose

Clone the repository:

```bash
git clone https://github.com/geek12b/deployed-ai-application.git
cd deployed-ai-application
```

Build and start the services:

```bash
docker compose up --build -d
```

Check service status:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs -f api
docker compose logs -f frontend
```

Open the application:

- **Web interface:** http://localhost:8501
- **API health check:** http://localhost:8000/health
- **Interactive API documentation:** http://localhost:8000/docs

Stop the services:

```bash
docker compose down
```

## API Usage

### Health Check

```bash
curl http://localhost:8000/health
```

Example response:

```json
{
  "status": "ok",
  "service": "deployed-ai-application"
}
```

### Direct Chat

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Explain retrieval-augmented generation.","mode":"chat"}'
```

### Agent Mode

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Calculate 347 * 29","mode":"agent"}'
```

Agent Mode can also retrieve information from the configured research collection. For example:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Search the research papers for synthetic OCT-A vessel maps generated from fundus images.","mode":"agent"}'
```

### Request Format

The `/chat` endpoint accepts a JSON object:

| Field | Type | Description |
|---|---|---|
| `message` | String | Required prompt, 1–4000 characters |
| `mode` | String | `chat` or `agent`; defaults to `chat` |

The response includes the generated `reply`, selected `mode`, and an optional `trace` containing agent execution details.

## Monitoring and Logs

The API logs request methods, paths, status codes, request durations, and errors.

Agent execution logs are configured through `AGENT_LOG_FILE` and are stored in the local `logs/` directory through the Docker volume mapping.

Inspect logs with:

```bash
docker compose logs -f api
tail -f logs/agent_runs.jsonl
```

## Design Notes

- The language model runs locally through Ollama.
- The API validates incoming requests and returns appropriate HTTP errors for failed AI requests.
- The frontend communicates with the backend through HTTP requests.
- The agent and research database are existing local dependencies, not standalone services in this Compose configuration.
- Docker Compose orchestrates the frontend and API containers.

## Future Improvements

- Add automated API integration tests.
- Add structured metrics and latency summaries.
- Improve retrieval and answer-quality evaluation.
- Add configuration options for model selection and service paths.
- Deploy the application to a remote environment.

## License

No license has been specified yet.

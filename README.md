# SecureLab Agent

[![CI](https://github.com/SadhanaSai/build-secure-ai-agents/actions/workflows/ci.yml/badge.svg)](https://github.com/SadhanaSai/build-secure-ai-agents/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue.svg)

SecureLab Agent is an AI agent service for security tasks, built with security controls treated as a core part of the design.

> **Status:** early development. The agent runs end to end with placeholder planning and execution steps; it does not call an LLM or security tools.

## Features

- **Agent graph** built with LangGraph. A planner breaks a task into steps, an executor runs them one at a time, and a router ends the run once every step has a result.
- **HTTP API** built on FastAPI, with a `/health` endpoint for liveness checks.
- **Backend-agnostic configuration** for the Claude API, OpenAI and OpenAI-compatible servers, Ollama, and MLX on Apple Silicon. Local backends need no API key.
- **Secret handling** through environment variables, with API keys held in `SecretStr` so they are masked in logs and tracebacks, and raw input hidden from validation errors.
- **Container image** that runs as a non-root user, with secrets and local files excluded from the build.
- **Docker Compose** setup that binds the API to localhost only and includes a health check.
- **Continuous integration** on GitHub Actions with read-only token permissions.
- **Security linting** with Ruff, including the Bandit (`S`) rule set.

## Requirements

- Python 3.12 or later
- GNU Make
- Docker with the Compose plugin (optional, for running in a container)

## Installation

```bash
git clone https://github.com/SadhanaSai/build-secure-ai-agents.git
cd build-secure-ai-agents
cp .env.example .env
make install
```

`make install` creates a virtual environment in `.venv` and installs the package with its development dependencies.

## Usage

### Run the agent

```bash
.venv/bin/python -m agent.graph "check this Dockerfile"
# Done: Analyze the request: check this Dockerfile
# Done: Summarize the findings
```

### Run the API locally

```bash
make run
curl http://127.0.0.1:8000/health
# {"status":"ok"}
```

### Run with Docker

```bash
make up     # build the image and start the service in the background
make down   # stop and remove the containers
```

The API is published on `127.0.0.1:8000` and is not reachable from other machines on your network.

## Configuration

Settings are read from environment variables, or from a `.env` file in the project root. See [`.env.example`](.env.example) for ready-to-use examples for each backend.

| Variable | Default | Description |
| --- | --- | --- |
| `SECURELAB_PROVIDER` | `ollama` | LLM backend: `anthropic`, `openai`, `ollama`, or `mlx` |
| `SECURELAB_MODEL` | none (required) | Model name, for example `llama3.2` or `claude-sonnet-5-5` |
| `SECURELAB_BASE_URL` | provider default | Override the backend endpoint |
| `SECURELAB_API_KEY` | none | API key for backends that require one |
| `SECURELAB_ENV` | `dev` | Runtime environment: `dev`, `test`, or `prod` |

Default endpoints:

| Provider | Endpoint |
| --- | --- |
| `anthropic` | Anthropic SDK default |
| `openai` | `https://api.openai.com/v1` |
| `ollama` | `http://localhost:11434/v1` |
| `mlx` | `http://localhost:8080/v1` |

When running in Docker with a model served on the host machine, set `SECURELAB_BASE_URL` to use `host.docker.internal` instead of `localhost`, for example `http://host.docker.internal:11434/v1`.

Never commit `.env`. It is excluded by `.gitignore` and `.dockerignore`.

## Development

| Command | Description |
| --- | --- |
| `make install` | Create the virtual environment and install dependencies |
| `make test` | Run the test suite with pytest |
| `make lint` | Run Ruff lint and format checks |
| `make run` | Start the API locally with auto-reload |
| `make up` | Build and start the service with Docker Compose |
| `make down` | Stop the Docker Compose services |

CI runs `make lint` and `make test` on every push to `main` and on every pull request.

## Project Structure

```
.
├── agent/
│   ├── config.py          # Settings loaded from the environment
│   ├── graph.py           # Agent graph and router
│   ├── nodes.py           # Agent graph nodes (planner, executor)
│   └── state.py           # Agent state schema
├── api/
│   └── main.py            # FastAPI application
├── tests/
│   ├── test_graph.py      # Graph and router tests
│   ├── test_health.py     # API tests
│   └── test_nodes.py      # Node tests
├── .github/workflows/
│   └── ci.yml             # Lint and test pipeline
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── pyproject.toml
└── .env.example
```

## Contributing

Contributions are welcome. Please open an issue to discuss a change before submitting a pull request. Before opening a pull request, make sure `make lint` and `make test` pass.

## Security

Please do not report security vulnerabilities in public issues. Use GitHub's private vulnerability reporting from the repository's **Security** tab instead.

## License

Released under the [MIT License](LICENSE).

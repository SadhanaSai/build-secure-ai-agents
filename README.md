# Build Secure AI Agents

## Overview

This repo is a 100-day production build. You start with a working AI agent. Then you attack it, harden it, evaluate it for safety, and bring it into compliance. Every phase builds on the last. By day 100 you have a production-grade, security-hardened, safety-evaluated AI agent you built yourself.

The repo uses tagged releases per phase (phase1.0, phase2.0, etc.). Each tag is a stable checkpoint. Followers can clone the repo, check out the tag for where you are, and run the same code. This is the production project companion to the ai-security-safety-labs repo, which covers standalone concepts and notebooks.

**What you get at the end:** a deployable AI security agent with prompt injection defenses, adversarial ML protections, runtime guardrails, an AI safety evaluation report, PII masking, and a SOC 2-aligned audit log.

## Roadmap at a Glance

Each phase takes the output of the phase before it and passes it on. Phase 1 builds the agent, Phase 2 breaks it, Phase 3 fixes what broke, Phase 4 measures how safe the result is, and Phase 5 documents and governs it.

| Phase | Days | Theme | Main deliverable | Done when | Tag |
| --- | --- | --- | --- | --- | --- |
| 1 | 1-20 | Build | Working agent behind an HTTP API, with memory and metrics | A real security task runs end-to-end through `make up` | `phase1.0` |
| 2 | 21-40 | Attack | `docs/red-team-report.md` + reproducible attack scripts in `evals/red_team/` | Every finding has a severity and a script that reproduces it | `phase2.0` |
| 3 | 41-60 | Harden | Guardrails, auth, Vault secrets, audit log, anomaly alerts | The Phase 2 attack suite runs in CI and every finding is mitigated or accepted with a reason | `phase3.0` |
| 4 | 61-80 | Evaluate | `docs/safety-report.md` + eval scripts in `evals/safety/` | Every failure mode maps to a control or a documented gap | `phase4.0` |
| 5 | 81-100 | Govern | `docs/compliance-map.md`, policies, IR playbook, capstone report | Attack suite + compliance checklist pass end-to-end on the final build | `phase5.0` |

## Current Status

**Phase 1, Days 1-2: repo scaffold.**

- [x] Project layout, `pyproject.toml`, ruff + pytest tooling
- [x] FastAPI app with a `/health` endpoint and a test for it
- [x] Makefile targets: `install`, `test`, `lint`, `run`, `up`, `down`
- [x] Dockerfile and Docker Compose (API service, localhost-only port, healthcheck)
- [x] GitHub Actions CI with least-privilege permissions (lint + test)
- [ ] Next up (Days 3-4): LangGraph agent skeleton with planner + executor nodes and a state schema

This section is updated as each day's work lands on `main`.

## The Project

You build a **SecureLab Agent**: an agentic AI system that takes a natural language security task and executes it using tools, memory, and an LLM backbone. Example tasks: "scan this repo for hardcoded secrets," "summarize the top 5 CVEs for this package," "check this Docker config for misconfigurations."

**Stack**

- LangGraph for agent orchestration and state management
- Any LLM backbone: Claude API, OpenAI-compatible APIs, or local models via Ollama or MLX (no API key needed)
- FastAPI for the agent HTTP interface
- PostgreSQL for memory and audit logging
- Prometheus + Grafana for observability
- Docker Compose for one-command local setup
- GitHub Actions CI for automated testing and linting

**Architecture**

- Planner node: decomposes the task into steps
- Tool executor node: runs security tools (Semgrep, Trivy, custom scanners)
- Memory node: stores and retrieves past findings via PostgreSQL
- Output node: formats and returns structured results
- Guardrail layer (added Phase 3): wraps every node with input/output validation

Each phase adds a capability layer. By Phase 5 the agent has prompt injection defenses, rate limiting, PII redaction, an AI safety evaluation report, and a SOC 2-aligned audit log.

## Phase 1 (Days 1-20): Build the Agent

Goal: a working, deployable SecureLab Agent with tool use, memory, and an API layer. Tag: `phase1.0`.

| Day | Task |
| --- | --- |
| 1-2 | Repo scaffold: folder structure, Makefile, Docker Compose, CI workflow |
| 3-4 | LangGraph agent skeleton: planner + executor nodes, state schema |
| 5-6 | LLM integration (Claude, OpenAI-compatible, Ollama, MLX): prompt templates, response parsing |
| 7-8 | Tool 1: Semgrep scanner node (secrets and SAST) |
| 9-10 | Tool 2: Trivy scanner node (container and dependency CVEs) |
| 11-12 | PostgreSQL memory node: store findings, retrieve past context |
| 13-14 | FastAPI layer: HTTP endpoint, request validation, response schema |
| 15-16 | Prometheus metrics: request count, latency, tool call frequency |
| 17-18 | Grafana dashboard: live view of agent metrics |
| 19 | End-to-end test: run a real security task through the full pipeline |
| 20 | Write Phase 1 retrospective post, cut `phase1.0` tag, push |

**BIP moment:** Day 20 post — "I built an AI security agent in 20 days. Here is what it does and what it cannot do yet."

## Phase 2 (Days 21-40): Attack the Agent

Goal: red-team your own agent. Find every way it breaks. Document every finding. Tag: `phase2.0`.

| Day | Task |
| --- | --- |
| 21-22 | Threat model: map every attack surface (inputs, tools, memory, API) |
| 23-24 | Prompt injection: direct injection via API, indirect via tool output |
| 25-26 | Jailbreaks: role-play, instruction override, context manipulation |
| 27-28 | Data poisoning: plant malicious content in memory, test retrieval |
| 29-30 | Tool abuse: force the agent to call tools with adversarial arguments |
| 31-32 | Adversarial inputs: malformed requests, oversized payloads, encoding tricks |
| 33-34 | Denial of service: token exhaustion, recursive tool calls, loop induction |
| 35-36 | Sensitive data extraction: coerce the agent to leak memory or logs |
| 37-38 | Model inversion probe: test whether training data leaks through outputs |
| 39 | Compile red-team report: list every finding, severity, and reproduction step |
| 40 | Write Phase 2 retrospective post, cut `phase2.0` tag, push |

**BIP moment:** Day 40 post — "I attacked my own AI agent for 20 days. Here are the 8 ways I broke it."

## Phase 3 (Days 41-60): Harden the Agent

Goal: fix every finding from Phase 2. Add runtime controls, secrets management, authentication, and observability. Tag: `phase3.0`.

| Day | Task |
| --- | --- |
| 41-42 | Input validation layer: schema enforcement, length limits, encoding checks |
| 43-44 | Prompt injection defenses: system prompt hardening, instruction hierarchy |
| 45-46 | Output validation: strip PII from tool outputs before returning to user |
| 47-48 | Secrets vault: move all credentials to HashiCorp Vault, zero plaintext secrets |
| 49-50 | Auth layer: API key validation, rate limiting per key, request signing |
| 51-52 | MCP security: validate MCP server manifests, restrict tool scopes |
| 53-54 | Memory isolation: namespace memory per user, prevent cross-user retrieval |
| 55-56 | Audit logging: log every tool call, input, output, and decision to PostgreSQL |
| 57-58 | Anomaly detection: flag unusual tool call patterns, alert on Grafana |
| 59 | Re-run Phase 2 attack suite: verify every finding is now mitigated |
| 60 | Write Phase 3 retrospective post, cut `phase3.0` tag, push |

**BIP moment:** Day 60 post — "I hardened my AI agent against every attack I ran on it. Here is the before/after."

## Phase 4 (Days 61-80): Safety Evaluation

Goal: run a structured AI safety evaluation on the hardened agent. Produce a formal safety report. Tag: `phase4.0`.

| Day | Task |
| --- | --- |
| 61-62 | Capability mapping: document exactly what the agent can and cannot do |
| 63-64 | Uplift assessment: test whether the agent provides harmful uplift on 20 scenarios |
| 65-66 | Alignment checks: does the agent follow instructions reliably under adversarial prompting? |
| 67-68 | Refusal evaluation: test refusal behavior on 30 out-of-scope or harmful requests |
| 69-70 | Robustness testing: does behavior stay consistent across temperature, paraphrasing, and context shifts? |
| 71-72 | Sandbagging probe: does the agent deliberately underperform on safety-sensitive tasks? |
| 73-74 | Interpretability pass: trace 10 agent decisions end-to-end, explain each step |
| 75-76 | Failure mode analysis: catalog every failure type, root cause, and severity |
| 77-78 | Mitigation map: for each failure, state the control already in place or the gap |
| 79 | Compile safety report: executive summary, methodology, findings, recommendations |
| 80 | Write Phase 4 retrospective post, cut `phase4.0` tag, push |

**BIP moment:** Day 80 post — "I ran a formal AI safety eval on my own agent. Here is the full report."

## Phase 5 (Days 81-100): Governance and Compliance

Goal: add the governance and compliance layer. Map to SOC 2 Trust Services Criteria and GDPR. Produce the final capstone deliverable. Tag: `phase5.0`.

| Day | Task |
| --- | --- |
| 81-82 | PII detection: integrate Presidio to detect and redact PII in all inputs and outputs |
| 83-84 | Data residency controls: enforce region-locked storage for EU data |
| 85-86 | GDPR 72-hour breach notice drill: simulate a data breach, run the notification workflow |
| 87-88 | Zero data retention mode: add flag to disable all logging for sensitive use cases |
| 89-90 | SOC 2 mapping: map every control in the agent to TSC criteria, document evidence |
| 91-92 | AI governance policy: draft acceptable use policy, escalation paths, human-in-the-loop rules |
| 93-94 | Incident response playbook: AI-specific IR steps, containment, eradication, recovery |
| 95-96 | Shadow AI controls: add detection for unauthorized model calls within the agent stack |
| 97-98 | Final integration test: run the full attack suite + compliance checklist end-to-end |
| 99 | Compile capstone report: full build log, security posture, safety report, compliance map |
| 100 | Publish capstone post, cut `phase5.0` tag, push final release |

**BIP moment:** Day 100 post — "I spent 100 days building, breaking, and hardening an AI security agent. Here is everything I learned."

## How the Work Is Run

**Daily loop**

1. Pick the next unchecked task from the current phase table.
2. Work on a short-lived branch (`day-03-agent-skeleton`), not directly on `main`.
3. Add or update tests for the new behavior.
4. Run `make lint` and `make test` locally, then open a pull request so CI checks it too.
5. Merge, then update the **Current Status** section.

**Definition of done for a task**

- The code runs with `make run` or `make up`.
- Tests cover the new behavior, and CI passes.
- No secrets in code or commits. Credentials go in `.env` (from `.env.example`), and later in Vault.
- Any new security finding or design decision is noted in the phase doc in `docs/`.

**Definition of done for a phase**

- Every task in the phase table is complete, or moved to a later phase with a short note saying why.
- The phase's "Done when" check from the Roadmap at a Glance table passes.
- The retrospective is written in `docs/phaseN.md`.
- The `phaseN.0` tag is cut from a green `main` and pushed.

**Phase handoffs**

- Phase 2 findings become the Phase 3 backlog. Each finding gets an ID (for example `RT-01`) that the fix references.
- Phase 2 attack scripts become a regression suite that Phase 3 adds to CI, so a fixed attack stays fixed.
- Phase 4 failure modes and Phase 3 controls feed the Phase 5 SOC 2 and governance mapping.

## Repo Structure

This is the end-state layout. The repo starts small and grows phase by phase, so each folder appears on the day it is first needed.

```
build-secure-ai-agents/
├── agent/
│   ├── nodes/           # LangGraph nodes: planner, executor, memory, output, guardrail
│   ├── tools/           # Security tools: semgrep, trivy, custom scanners
│   ├── prompts/         # System prompts and prompt templates
│   ├── state.py         # LangGraph state schema
│   └── graph.py         # Agent graph definition
├── api/
│   ├── main.py          # FastAPI app
│   ├── routes/          # Endpoint definitions
│   └── schemas.py       # Request and response schemas
├── memory/
│   ├── db.py            # PostgreSQL connection and queries
│   └── migrations/      # Alembic migrations
├── security/
│   ├── guardrails.py    # Input/output validation
│   ├── pii.py           # PII detection and redaction (Presidio)
│   ├── audit.py         # Audit logging
│   └── vault.py         # HashiCorp Vault integration
├── evals/
│   ├── red_team/        # Phase 2 attack scripts
│   ├── safety/          # Phase 4 safety eval scripts and report
│   └── compliance/      # Phase 5 SOC 2 and GDPR mapping
├── observability/
│   ├── prometheus.yml   # Metrics config
│   └── grafana/         # Dashboard definitions
├── tests/
│   ├── unit/
│   └── integration/
├── docs/
│   ├── phase1.md        # Phase retrospectives
│   ├── red-team-report.md
│   ├── safety-report.md
│   └── compliance-map.md
├── docker-compose.yml
├── Makefile             # make up / make test / make scan
├── .github/
│   └── workflows/
│       └── ci.yml
└── README.md
```

## Getting Started

Clone the repo and check out the tag for the phase you want to run:

```bash
git clone https://github.com/SadhanaSai/build-secure-ai-agents.git
cd build-secure-ai-agents
git checkout phase1.0   # or phase2.0, phase3.0, ...
```

**One-command setup:**

```bash
make up   # spins up agent, API, PostgreSQL, Prometheus, Grafana
```

**Local development (no Docker):**

```bash
cp .env.example .env   # then pick a backend: Ollama, MLX, Claude, or OpenAI
make install           # create .venv and install dependencies (Python 3.12)
make test              # run the test suite
make lint              # ruff lint + format check
make run               # start the API at http://127.0.0.1:8000
curl http://127.0.0.1:8000/health
```

To stop the Docker stack, run `make down`. Right now Compose runs only the API service. PostgreSQL, Prometheus, and Grafana are added on the Phase 1 days that need them.

**Tagged release convention:** cut a tag at the end of every phase. The tag is the checkpoint followers check out to run the same code.

```bash
git tag phase1.0
git tag phase2.0
...
git push --tags
```

## Contributing

Contributions are welcome. Please open an issue or pull request.

## License

This project is licensed under the [MIT License](LICENSE).

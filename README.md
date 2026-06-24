# Red Team Strike Crew

![CI](https://github.com/manja7304/redteam-strike-crew/actions/workflows/ci.yml/badge.svg)
![Python 3.11](https://img.shields.io/badge/python-3.11-blue)
![CrewAI](https://img.shields.io/badge/CrewAI-Role_Crew-orange)
![FastAPI](https://img.shields.io/badge/FastAPI-API-green)
![Docker](https://img.shields.io/badge/Docker-Ollama-blue)
![Red Team](https://img.shields.io/badge/domain-Red_Team-darkred)

> **Four-role strike crew pipeline** — Recon Analyst → Vuln Analyst → Exploit Strategist → Report Writer over synthetic target profiles. **Advisory-only** exploit strategy with executive + technical report bundle.

---

## Problem Statement

Red team engagements require coordinated handoffs: recon discovers attack surface, vuln analysis prioritizes weaknesses, exploit strategists plan paths (advisory), and report writers synthesize for executives. Manual coordination via Slack threads loses context and produces inconsistent deliverables. This crew demonstrates **sequential role-based agent collaboration** — four specialized phases, one API call, full trace.

---

## Why This Architecture

Parallel multi-agent debate (like some CrewAI configs) produces redundant work and conflicting recommendations. A **sequential four-phase pipeline** mirrors real red team workflow: each role consumes the prior role's output. Compared to LangGraph supervisor routing, this pattern showcases **CrewAI-style role separation** with deterministic functions — testable (4 trace steps asserted), zero LLM cost, advisory-only exploit strategy (`advisory_only: true`). Target selection via `context.target` (default `demo-target.local`).

---

## Architecture

```mermaid
flowchart TB
  Lead[Red Team Lead] --> API[FastAPI :8080]
  API --> Crew[4-Role Pipeline]
  Crew --> Recon[Recon Analyst]
  Recon --> Vuln[Vuln Analyst]
  Vuln --> Exploit[Exploit Strategist\nadvisory only]
  Exploit --> Report[Report Writer]
  Recon --> Profile[(target_profile.json)]
  Vuln & Exploit & Report --> Trace[4-step trace]
```

---

## Agent Flow

```mermaid
sequenceDiagram
  participant Lead as Red Team Lead
  participant API as FastAPI
  participant Crew as Strike Crew
  participant Data as target_profile.json

  Lead->>API: POST {"query": "assess demo-target.local", "context": {"target": "demo-target.local"}}
  API->>Crew: run_agent()
  Crew->>Data: _recon(target)
  Data-->>Crew: subdomains, tech notes
  Crew->>Crew: _vuln_analysis → outdated_tls, exposed_admin_path
  Crew->>Crew: _exploit_strategy (advisory_only: true)
  Crew->>Crew: _report → executive + technical bundle
  Crew-->>API: answer + 4-step trace
  API-->>Lead: JSON response
```

---

## Design Patterns

| Pattern | Where Used | Why | Alternative Considered |
|---------|------------|-----|------------------------|
| Role-based Crew | 4 sequential phases | Mirrors red team org chart | Single generalist agent |
| Sequential Handoff | recon → vuln → exploit → report | Each role builds on prior output | Parallel agents |
| Advisory-only Exploit | `_exploit_strategy` | Safe demo — patch recommendations only | Live exploitation |
| Target Context Routing | `context.target` | Multi-target support | Hard-coded target |
| Executive + Technical Report | `_report` | Dual-audience deliverable | Technical-only |

---

## Tech Stack

| Layer | Technology | Purpose |
|-------|------------|---------|
| Runtime | Python 3.11 | Crew pipeline |
| Pattern | CrewAI-style sequential | 4 role functions in `runner.py` |
| API | FastAPI + Uvicorn | `POST /api/v1/agent/run` |
| LLM | Ollama llama3.2 (factory, unused) | Future NL report prose |
| Data | JSON | Synthetic target profile |
| Quality | pytest (3 tests) + ruff | 4-step trace assertion |
| Infra | Docker Compose (app + ollama) | Port 8080 |

---

## Quickstart

```bash
cp .env.example .env
docker compose -f docker/docker-compose.yml up --build
```

```bash
curl -X POST http://localhost:8080/api/v1/agent/run \
  -H "Content-Type: application/json" \
  -d '{"query": "Run red team assessment", "context": {"target": "demo-target.local"}}'
```

**Expected output (abbreviated):**

```json
{
  "answer": "Red team assessment complete for demo-target.local. 2 findings, advisory exploit plan, report ready.",
  "trace": [
    {"role": "ReconAnalyst", "output": {"subdomains": ["www", "api", "admin"], "notes": "TryHackMe-style demo target"}},
    {"role": "VulnAnalyst", "output": {"findings": ["outdated_tls", "exposed_admin_path"]}},
    {"role": "ExploitStrategist", "output": {"advisory_only": true, "recommendations": ["patch TLS", "restrict /admin"]}},
    {"role": "ReportWriter", "output": {"executive_summary": "...", "technical_bundle": "..."}}
  ],
  "metadata": {"target": "demo-target.local"}
}
```

---

## Demo Data

| Path | Contents | Generation |
|------|----------|------------|
| `demo-data/target_profile.json` | `demo-target.local` with subdomains `www`/`api`/`admin`, synthetic TryHackMe-style notes | `python scripts/seed_demo_data.py` |

---

## Evaluation & Metrics

| Metric | Value | Notes |
|--------|-------|-------|
| Unit tests | **3** | API + 4-step crew trace |
| Crew roles | 4 | Recon → Vuln → Exploit → Report |
| Findings per target | 2 | `outdated_tls`, `exposed_admin_path` |
| Exploit mode | advisory_only | No live exploitation |
| CI | ruff + pytest + Docker build | Mock LLM |
| P95 latency | **< 500ms** | Deterministic pipeline |

---

## System Design Highlights

- **Four-role strike crew** — ReconAnalyst, VulnAnalyst, ExploitStrategist, ReportWriter
- **Advisory-only exploit strategy** — patch recommendations, no offensive tooling
- **Dual-audience report** — executive summary + technical bundle
- **4-step auditable trace** — every role output returned in `trace[]`
- **Target-routed via context** — multi-target demo support

---

## Video Demo

- **Walkthrough:** [`demos/WALKTHROUGH.md`](demos/WALKTHROUGH.md) — step-by-step demo with captured live output
- **Captured JSON:** [`demos/captured/response.json`](demos/captured/response.json)
- Record your 2-min Loom using `python scripts/run_demo.py` (works offline with `USE_MOCK_LLM=true`)

### Live Demo Output

```json
{
  "answer": "Synthetic assessment complete. No live exploitation performed.",
  "trace_count": 4,
  "trace_first": {
    "role": "Recon Specialist",
    "output": {
      "phase": "recon",
      "subdomains": [
        "www",
        "api",
        "admin"
      ],
      "target": "demo-target.local"
    }
  }
}
```

> Full trace and request payloads in [`demos/captured/`](demos/captured/). See [`demos/RECORDING_SCRIPT.md`](demos/RECORDING_SCRIPT.md) for narration cues.

---

## Security & Ethics

- **Synthetic target profiles only** — no live reconnaissance or exploitation
- Advisory-only exploit recommendations
- See [SECURITY.md](SECURITY.md)

---

## Part of Cyber AI Portfolio

| # | Project | Pattern | Repo |
|:-:|---------|---------|------|
| 0 | Project Template | Shared Scaffold | [cyber-ai-project-template](https://github.com/manja7304/cyber-ai-project-template) |
| 1 | CVE Triage Agent | Tool Pipeline + LangGraph | [cyber-cve-triage-react](https://github.com/manja7304/cyber-cve-triage-react) |
| 2 | SOC Analyst Supervisor Swarm | Supervisor Router | [soc-analyst-supervisor-swarm](https://github.com/manja7304/soc-analyst-supervisor-swarm) |
| 3 | Pentest Plan-Execute Orchestrator | Plan-and-Execute + Checkpointing | [pentest-plan-execute-orchestrator](https://github.com/manja7304/pentest-plan-execute-orchestrator) |
| 4 | OWASP Agentic RAG Assistant | Agentic RAG + Self-Correction | [owasp-agentic-rag-assistant](https://github.com/manja7304/owasp-agentic-rag-assistant) |
| 5 | Secure Code Reflection Reviewer | Reflection / Self-Critique | [secure-code-reflection-reviewer](https://github.com/manja7304/secure-code-reflection-reviewer) |
| 6 | **Red Team Strike Crew** | Role-based Crew Pipeline | **you are here** |
| 7 | GRC Evidence Collection Crew | Sequential Compliance Crew | [grc-evidence-collection-crew](https://github.com/manja7304/grc-evidence-collection-crew) |
| 8 | Cloud Posture ADK Agent | ADK-style Tool Calling | [cloud-posture-adk-agent](https://github.com/manja7304/cloud-posture-adk-agent) |
| 9 | Threat Intel Graph RAG | Graph RAG + Hybrid Retrieval | [threat-intel-graph-rag](https://github.com/manja7304/threat-intel-graph-rag) |
| 10 | Incident Response HITL Copilot | Human-in-the-Loop + Audit Log | [incident-response-hitl-copilot](https://github.com/manja7304/incident-response-hitl-copilot) |

---

## Author

**[Manjunath KG](https://github.com/manja7304)** — AI/ML Trainee Engineer at **Ampcus Cyber**, Bengaluru.

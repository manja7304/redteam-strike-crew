# Demo Walkthrough — Red Team Strike Crew

**Pattern:** CrewAI Sequential Crew  
**Captured:** 2026-06-24 with `USE_MOCK_LLM=true` (no Docker/Ollama required)

---

## Prerequisites

```bash
cp .env.example .env   # optional for mock demo
pip install -r requirements.txt
```

---

## Step 1 — One-command demo

```bash
export USE_MOCK_LLM=true
python scripts/run_demo.py
```

This runs the same FastAPI `TestClient` path as CI — real code, real JSON output.

### Step 2 — Agent API call

```bash
curl -X POST http://localhost:8080/api/v1/agent/run \
  -H "Content-Type: application/json" \
  -d '{"query": "assess demo-target.local"}'
```

Or offline (no server):

```bash
USE_MOCK_LLM=true python scripts/run_demo.py
```

**Request (`demos/captured/request.json`):**

```json
{
  "query": "assess demo-target.local"
}
```

**Response (`demos/captured/response.json`):**

```json
{
  "answer": "Synthetic assessment complete. No live exploitation performed.",
  "trace": [
    {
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
    },
    {
      "role": "Vulnerability Analyst",
      "output": {
        "phase": "vuln_analysis",
        "findings": [
          "outdated_tls",
          "exposed_admin_path"
        ],
        "from": "demo-target.local"
      }
    },
    {
      "role": "Exploit Strategist",
      "output": {
        "phase": "exploit_strategy",
        "advisory_only": true,
        "recommendations": [
          "patch_tls",
          "restrict_admin"
        ]
      }
    },
    {
      "role": "Report Writer",
      "output": {
        "executive_summary": "Synthetic assessment complete. No live exploitation performed.",
        "technical": {
          "recon": {
            "phase": "recon",
            "subdomains": [
              "www",
              "api",
              "admin"
            ],
            "target": "demo-target.local"
          },
          "vulns": {
            "phase": "vuln_analysis",
            "findings": [
              "outdated_tls",
              "exposed_admin_path"
            ],
            "from": "demo-target.local"
          },
          "strategy": {
            "phase": "exploit_strategy",
            "advisory_only": true,
            "recommendations": [
              "patch_tls",
              "restrict_admin"
            ]
          }
        }
      }
    }
  ],
  "metadata": {
    "target": "demo-target.local"
  }
}
```

### Step 3 — Agent trace excerpt

```json
[
  {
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
  },
  {
    "role": "Vulnerability Analyst",
    "output": {
      "phase": "vuln_analysis",
      "findings": [
        "outdated_tls",
        "exposed_admin_path"
      ],
      "from": "demo-target.local"
    }
  }
]
```

---

## Architecture callout (2-min video)

> CrewAI 4-role sequential crew: Recon → VulnScan → ExploitAdvisor → ReportWriter over synthetic target profile.

Highlight in your recording:

1. **Problem → pattern** — why this agent architecture fits the security domain
2. **Tool/trace output** — show structured JSON, not just the final answer
3. **`docs/architecture.md`** — Mermaid diagram for the close

---

## Artifacts

| File | Description |
|------|-------------|
| [`demos/captured/request.json`](captured/request.json) | API request payload |
| [`demos/captured/response.json`](captured/response.json) | Live captured response |
| [`demos/captured/trace.json`](captured/trace.json) | Agent trace array |
| [`demos/captured/terminal-session.txt`](captured/terminal-session.txt) | Terminal replay for Loom |

---

## Record your video

```bash
python scripts/run_demo.py
```

Use [`demos/RECORDING_SCRIPT.md`](RECORDING_SCRIPT.md) for shot list and narration cues.

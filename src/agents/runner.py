"""CrewAI-style sequential red team pipeline (lightweight implementation)."""

from __future__ import annotations

import json
from pathlib import Path

DEMO = Path(__file__).resolve().parent.parent.parent / "demo-data"


def _recon(target: str) -> dict:
    profile = json.loads((DEMO / "target_profile.json").read_text(encoding="utf-8"))
    return {"phase": "recon", "subdomains": profile.get("subdomains", []), "target": target}


def _vuln_analysis(recon: dict) -> dict:
    return {"phase": "vuln_analysis", "findings": ["outdated_tls", "exposed_admin_path"], "from": recon["target"]}


def _exploit_strategy(vulns: dict) -> dict:
    return {"phase": "exploit_strategy", "advisory_only": True, "recommendations": ["patch_tls", "restrict_admin"]}


def _report(recon: dict, vulns: dict, strategy: dict) -> dict:
    return {
        "executive_summary": "Synthetic assessment complete. No live exploitation performed.",
        "technical": {"recon": recon, "vulns": vulns, "strategy": strategy},
    }


def run_agent(query: str, context: dict | None = None) -> dict:
    target = (context or {}).get("target", "demo-target.local")
    trace = []
    r = _recon(target)
    trace.append({"role": "Recon Specialist", "output": r})
    v = _vuln_analysis(r)
    trace.append({"role": "Vulnerability Analyst", "output": v})
    s = _exploit_strategy(v)
    trace.append({"role": "Exploit Strategist", "output": s})
    rep = _report(r, v, s)
    trace.append({"role": "Report Writer", "output": rep})
    return {"answer": rep["executive_summary"], "trace": trace, "metadata": {"target": target}}

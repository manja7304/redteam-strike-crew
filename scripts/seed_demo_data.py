#!/usr/bin/env python3
import json
from pathlib import Path
DEMO = Path(__file__).resolve().parent.parent / "demo-data"
DEMO.mkdir(parents=True, exist_ok=True)
(DEMO / "target_profile.json").write_text(json.dumps({
    "target": "demo-target.local",
    "subdomains": ["www", "api", "admin"],
    "recon_notes": "Synthetic TryHackMe-style output",
}, indent=2), encoding="utf-8")
print("Seeded red team target profile")

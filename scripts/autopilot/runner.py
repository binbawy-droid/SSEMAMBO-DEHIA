"""BINBAWY cloud-autopilot foundation.

This first stage performs a safe configuration audit only. It never prints
secret values, submits Kaggle work, changes repositories, publishes products,
or moves money. External execution adapters are added behind approval gates.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
from datetime import datetime, timezone
from pathlib import Path

SECRET_NAMES = (
    "GROQ_API_KEY",
    "GEMINI_API_KEY",
    "KAGGLE_USERNAME",
    "KAGGLE_KEY",
    "GUMROAD_ACCESS_TOKEN",
)

def build_audit() -> dict:
    configured = {name: bool(os.getenv(name, "").strip()) for name in SECRET_NAMES}
    return {
        "schema_version": 1,
        "system": "BINBAWY TECH UG Cloud Autopilot",
        "mode": "audit",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "runtime": {"platform": platform.platform(), "python": platform.python_version()},
        "providers": {
            "groq": {"configured": configured["GROQ_API_KEY"], "status": "credentials_present" if configured["GROQ_API_KEY"] else "not_configured"},
            "gemini": {"configured": configured["GEMINI_API_KEY"], "status": "credentials_present" if configured["GEMINI_API_KEY"] else "not_configured"},
            "kaggle": {"configured": configured["KAGGLE_USERNAME"] and configured["KAGGLE_KEY"], "status": "credentials_present" if configured["KAGGLE_USERNAME"] and configured["KAGGLE_KEY"] else "not_configured"},
            "gumroad": {"configured": configured["GUMROAD_ACCESS_TOKEN"], "status": "credentials_present" if configured["GUMROAD_ACCESS_TOKEN"] else "not_configured"},
        },
        "safety": {
            "external_actions_enabled": False,
            "kaggle_submission_enabled": False,
            "storefront_publishing_enabled": False,
            "financial_transfers_enabled": False,
            "production_mutations_enabled": False,
            "secret_values_logged": False,
        },
        "next_stage": "Implement scoped adapters, live provider checks, critic gates, and approval-backed execution.",
    }

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("audit",), default="audit")
    parser.add_argument("--output", default="artifacts/autopilot-audit.json")
    args = parser.parse_args()
    report = build_audit()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    summary = {key: value for key, value in report.items() if key != "runtime"}
    print(json.dumps(summary, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

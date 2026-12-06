"""Aggregate read-only summaries for the firmware target inventory."""
from __future__ import annotations

from collections import Counter


def summarize_firmware_targets(records: list[dict]) -> dict:
    """Count firmware targets by protocol, role, and evidence status."""
    return {
        "total": len(records),
        "by_protocol": dict(sorted(Counter(item["protocol"] for item in records).items())),
        "by_role": dict(sorted(Counter(item["firmware_role"] for item in records).items())),
        "by_status": dict(sorted(Counter(item["status"] for item in records).items())),
    }

"""Offline audit helpers for firmware evidence freshness and source metadata."""
from __future__ import annotations

from datetime import date
from urllib.parse import urlparse


def audit_firmware_evidence(
    records: list[dict],
    *,
    as_of: date | None = None,
    stale_after_days: int = 180,
) -> list[dict]:
    """Return evidence issues without changing compatibility or verification status.

    This is an offline metadata audit. It does not check remote availability or
    whether a source's current contents still support a claim.
    """
    if stale_after_days < 0:
        raise ValueError("stale_after_days must be zero or greater")
    today = as_of or date.today()
    findings: list[dict] = []

    def add(target_id: str, source_url: str | None, issue: str, **extra: object) -> None:
        findings.append({"target_id": target_id, "source_url": source_url, "issue": issue, **extra})

    for index, record in enumerate(records, start=1):
        target_id = str(record.get("target_id") or f"record-{index}")
        evidence = record.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            add(target_id, None, "missing_evidence")
            continue
        seen_urls: set[str] = set()
        for item_index, item in enumerate(evidence, start=1):
            if not isinstance(item, dict):
                add(target_id, None, "invalid_evidence_item", evidence_index=item_index)
                continue
            url = item.get("source_url")
            parsed = urlparse(url) if isinstance(url, str) else None
            valid_url = parsed is not None and parsed.scheme in {"http", "https"} and bool(parsed.netloc)
            if not valid_url:
                add(target_id, url if isinstance(url, str) else None, "invalid_source_url", evidence_index=item_index)
            elif url in seen_urls:
                add(target_id, url, "duplicate_source_url", evidence_index=item_index)
            else:
                seen_urls.add(url)

            source_type = item.get("source_type")
            if not isinstance(source_type, str) or not source_type.strip():
                add(target_id, url if isinstance(url, str) else None, "missing_source_type", evidence_index=item_index)

            observed_raw = item.get("observed_at")
            if not isinstance(observed_raw, str) or not observed_raw.strip():
                add(target_id, url if isinstance(url, str) else None, "missing_observed_at", evidence_index=item_index)
                continue
            try:
                observed = date.fromisoformat(observed_raw)
            except ValueError:
                add(target_id, url if isinstance(url, str) else None, "invalid_observed_at", evidence_index=item_index)
                continue
            age_days = (today - observed).days
            if age_days < 0:
                add(target_id, url if isinstance(url, str) else None, "future_observed_at", evidence_index=item_index, age_days=age_days)
            elif age_days > stale_after_days:
                add(target_id, url if isinstance(url, str) else None, "stale_evidence", evidence_index=item_index, age_days=age_days)
    return findings

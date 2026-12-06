from scripts.test_run_summary import build_summary, render_text


def test_empty_registry_summary_is_explicitly_zero():
    summary = build_summary([])
    assert summary["total"] == 0
    assert summary["completed"] == 0
    assert summary["pending"] == 0
    assert summary["by_status"] == {}
    assert summary["by_protocol"] == {}


def test_summary_counts_status_and_protocol_without_device_details():
    summary = build_summary([
        {"status": "pass", "protocol": "meshcore", "device": "Example board"},
        {"status": "planned", "protocol": "meshtastic", "device": "Another board"},
    ])
    assert summary["passed"] == 1
    assert summary["pending"] == 1
    assert summary["by_protocol"] == {"meshcore": 1, "meshtastic": 1}
    rendered = render_text(summary)
    assert "Hardware test runs: 2" in rendered
    assert "Example board" not in rendered
    assert rendered.endswith("\n")

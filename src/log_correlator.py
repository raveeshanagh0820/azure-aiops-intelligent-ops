"""Alert noise reduction & AI-assisted RCA recommendation engine."""
from collections import defaultdict


def deduplicate_alerts(alerts: list[dict]) -> dict:
    """Group noisy alerts by service and root signal to reduce alert fatigue."""
    grouped = defaultdict(list)
    for alert in alerts:
        key = (alert.get("service", "unknown"), alert.get("signal", "generic"))
        grouped[key].append(alert)
    return {
        f"{svc}:{sig}": {"count": len(items), "remediation": f"Inspect {svc} pods and Azure Monitor logs for {sig}"}
        for (svc, sig), items in grouped.items()
    }


if __name__ == "__main__":
    sample = [
        {"service": "aks-ingress", "signal": "HighCPU"},
        {"service": "aks-ingress", "signal": "HighCPU"},
        {"service": "aks-ingress", "signal": "HighCPU"},
    ]
    print(deduplicate_alerts(sample))

"""Z-Score based predictive anomaly detector for CPU/Memory/Disk telemetry."""
import statistics


def detect_anomalies(series: list[float], z_threshold: float = 2.5) -> list[dict]:
    """Return indices and values where telemetry deviates beyond z_threshold."""
    if len(series) < 3:
        return []
    mean = statistics.mean(series)
    stdev = statistics.stdev(series) or 1e-9
    anomalies = []
    for idx, val in enumerate(series):
        z = abs((val - mean) / stdev)
        if z >= z_threshold:
            anomalies.append({"index": idx, "value": val, "z_score": round(z, 2)})
    return anomalies


if __name__ == "__main__":
    cpu_samples = [42.0, 44.5, 41.8, 43.2, 45.0, 42.9, 94.7, 43.5]
    print("Detected anomalies:", detect_anomalies(cpu_samples))

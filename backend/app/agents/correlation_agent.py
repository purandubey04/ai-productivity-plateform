from typing import Dict, Any, List


class CorrelationAgent:
    """
    Correlates logs, metrics and recent changes
    to identify likely causal relationships.
    """

    def correlate(
        self,
        evidence: Dict[str, List[Dict[str, Any]]],
    ) -> Dict[str, Any]:

        signals = []

        logs = evidence.get("logs", [])
        metrics = evidence.get("metrics", [])
        changes = evidence.get("changes", [])

        # Log signals
        timeout_logs = [
            log
            for log in logs
            if "timeout" in log.get("message", "").lower()
        ]

        pool_logs = [
            log
            for log in logs
            if "pool" in log.get("message", "").lower()
        ]

        if timeout_logs:
            signals.append({
                "signal": "database_timeout",
                "strength": 0.90,
            })

        if pool_logs:
            signals.append({
                "signal": "connection_pool_exhaustion",
                "strength": 0.95,
            })

        # Metric signals
        for metric in metrics:

            if (
                metric.get("metric") == "db_connection_pool"
                and metric.get("value", 0) >= 90
            ):
                signals.append({
                    "signal": "database_pool_critical",
                    "strength": 0.97,
                })

            if (
                metric.get("metric") == "api_latency"
                and metric.get("value", 0) >= 3000
            ):
                signals.append({
                    "signal": "high_api_latency",
                    "strength": 0.85,
                })

        # Change correlation
        recent_changes = [
            change
            for change in changes
            if change.get("minutes_before_incident", 999) <= 30
        ]

        if recent_changes:
            signals.append({
                "signal": "recent_deployment",
                "strength": 0.80,
            })

        return {
            "signals": signals,
            "recent_changes": recent_changes,
            "signal_count": len(signals),
        }
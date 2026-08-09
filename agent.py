def decide_action(is_anomaly: bool, risk_score: int) -> str:
    if not is_anomaly:
        return "ALLOW"
    if risk_score >= 70:
        return "BLOCK"
    return "MONITOR"

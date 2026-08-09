from datetime import datetime, timezone

blocked_ips = set()

def take_action(ip: str, action: str) -> dict:
    # Safe demo response: no host firewall modification.
    timestamp = datetime.now(timezone.utc).isoformat()

    if action == "BLOCK":
        blocked_ips.add(ip)
        message = f"Simulated block applied to {ip}"
    elif action == "MONITOR":
        message = f"Monitoring {ip}"
    else:
        message = f"Allowed {ip}"

    return {
        "action": action,
        "message": message,
        "timestamp": timestamp,
    }

from datetime import datetime, timezone
from threading import Lock

from fastapi import FastAPI, HTTPException

from backend.agent import decide_action
from backend.detector import detect_anomaly
from backend.monitor import generate_traffic, sniff_packets
from backend.response import blocked_ips, take_action

app = FastAPI(
    title="AEGIS Cybersecurity API",
    version="1.0.0",
    description="Hackathon prototype for AI-assisted anomaly detection."
)

logs = []
logs_lock = Lock()

def process_event(ip: str, packet_size: int, request_count: int):
    detection = detect_anomaly(request_count)
    action = decide_action(detection["is_anomaly"], detection["risk_score"])
    response = take_action(ip, action)

    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "ip": ip,
        "packet_size": packet_size,
        "request_count": request_count,
        "anomaly": detection["is_anomaly"],
        "risk_score": detection["risk_score"],
        "action": action,
        "response": response["message"],
    }

    with logs_lock:
        logs.append(event)
        if len(logs) > 500:
            del logs[:-500]

    return event

@app.get("/")
def root():
    return {"name": "AEGIS", "status": "online"}

@app.get("/run")
def run_simulated_detection():
    ip, request_count = generate_traffic()
    return process_event(ip, 0, request_count)

@app.get("/logs")
def get_logs():
    with logs_lock:
        return list(reversed(logs))

@app.get("/blocked")
def get_blocked():
    return sorted(blocked_ips)

@app.post("/clear")
def clear_state():
    with logs_lock:
        logs.clear()
    blocked_ips.clear()
    return {"status": "cleared"}

@app.post("/sniff")
def start_packet_sniffing(duration: int = 10):
    if duration < 1 or duration > 60:
        raise HTTPException(400, "duration must be between 1 and 60 seconds")

    def handle_packet(ip, size, count):
        process_event(ip, size, count)

    sniff_packets(handle_packet, duration=duration)
    return {"status": "completed", "duration": duration}

import time
import requests
import streamlit as st

API = "http://127.0.0.1:8000"

st.set_page_config(page_title="AEGIS", page_icon="🛡️", layout="wide")
st.title("🛡️ AEGIS — Agentic AI Cybersecurity Dashboard")
st.caption("Hackathon prototype • defensive monitoring and safe simulated response")

try:
    logs = requests.get(f"{API}/logs", timeout=3).json()
    blocked = requests.get(f"{API}/blocked", timeout=3).json()
except requests.RequestException:
    st.error("FastAPI backend is not running. Start: uvicorn backend.app:app --reload")
    st.stop()

anomalies = sum(1 for x in logs if x["anomaly"])
threats = sum(1 for x in logs if x["action"] == "BLOCK")

c1, c2, c3 = st.columns(3)
c1.metric("Events", len(logs))
c2.metric("Anomalies", anomalies)
c3.metric("Simulated Blocks", threats)

st.divider()

b1, b2, b3 = st.columns(3)
with b1:
    if st.button("▶ Run Detection", use_container_width=True):
        requests.get(f"{API}/run", timeout=5)
        st.rerun()
with b2:
    if st.button("📡 Sniff 10s", use_container_width=True):
        with st.spinner("Capturing authorized packet metadata..."):
            requests.post(f"{API}/sniff?duration=10", timeout=20)
        st.rerun()
with b3:
    if st.button("🧹 Clear Data", use_container_width=True):
        requests.post(f"{API}/clear", timeout=5)
        st.rerun()

st.subheader("📜 Recent Security Events")
st.dataframe(logs[:50], use_container_width=True) if logs else st.info("No events yet.")

st.subheader("🚫 Simulated Block List")
st.write(blocked if blocked else "No IPs blocked.")

if st.checkbox("Auto-refresh every 3 seconds"):
    time.sleep(3)
    st.rerun()

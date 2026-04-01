import streamlit as st
import json
import os
import pandas as pd
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="Sentinel Dashboard", layout="wide")

st.title("🛡️ Sentinel - Real-Time Security Dashboard")

# ✅ AUTO REFRESH every 2 sec
st_autorefresh(interval=2000, key="refresh")

METRICS_FILE = "data/metrics.json"
LOG_FILE = r"D:/nginx/nginx-1.29.5/logs/access.log"

def load_metrics():
    if not os.path.exists(METRICS_FILE):
        return {
            "total_requests": 0,
            "malicious_requests": 0,
            "normal_requests": 0,
            "ip_counter": {}
        }

    with open(METRICS_FILE, "r") as f:
        return json.load(f)

metrics = load_metrics()

total = metrics.get("total_requests", 0)
attacks = metrics.get("malicious_requests", 0)
normal = metrics.get("normal_requests", 0)
ips = metrics.get("ip_counter", {})

# ==============================
# METRICS
# ==============================

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Requests", total)
col2.metric("Attacks Detected", attacks)
col3.metric("Normal Requests", normal)
col4.metric("Unique Attacking IPs", len(ips))

# ==============================
# ATTACK RATE
# ==============================

st.subheader("📊 Attack Rate")

if total > 0:
    st.metric("Attack Rate (%)", f"{(attacks/total)*100:.2f}%")
else:
    st.metric("Attack Rate (%)", "0%")

# ==============================
# STATUS
# ==============================

st.subheader("⚡ System Status")

if attacks > 0:
    st.error("🚨 Attacks Detected")
else:
    st.success("✅ System Secure")

# ==============================
# TOP ATTACKER
# ==============================

if ips:
    top_ip = max(ips, key=ips.get)
    st.warning(f"🔥 Top Attacker: {top_ip}")

# ==============================
# GRAPH
# ==============================

st.subheader("📊 Attack Distribution")

if ips:
    df = pd.DataFrame(list(ips.items()), columns=["IP", "Count"])
    st.bar_chart(df.set_index("IP"))
else:
    st.info("No attacks recorded yet")

# ==============================
# TABLE
# ==============================

st.subheader("📋 Attack Details")

if ips:
    df = pd.DataFrame(list(ips.items()), columns=["IP", "Count"])
    st.dataframe(df)

# ==============================
# LOGS
# ==============================

st.subheader("📄 Live Logs")

if os.path.exists(LOG_FILE):
    with open(LOG_FILE, "r", encoding="utf-8", errors="ignore") as f:
        st.code("".join(f.readlines()[-15:]))
else:
    st.warning("Log file not found")
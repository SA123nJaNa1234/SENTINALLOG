import time
import pickle
import re
import tensorflow as tf
import subprocess
import json
import os
from collections import defaultdict
from urllib.parse import unquote
from src.email_alert import send_alert

LOG_FILE = r"D:/nginx/nginx-1.29.5/logs/access.log"
BLOCKED_IP_FILE = r"D:/nginx/nginx-1.29.5/conf/blocked_ips.conf"
NGINX_EXE = r"D:/nginx/nginx-1.29.5/nginx.exe"
METRICS_FILE = "data/metrics.json"

ATTACK_THRESHOLD = 3
PREDICTION_THRESHOLD = 0.5

attack_counter = defaultdict(int)
alerted_ips = set()

with open("src/tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

model = tf.keras.models.load_model("src/best_sentinel_model.keras")

print("✅ SentinelLog Monitor Running\n")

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

def save_metrics(data):
    with open(METRICS_FILE, "w") as f:
        json.dump(data, f, indent=4)

def extract_uri_from_log(log_line):
    match = re.search(r'"[A-Z]+\s([^"]+)\sHTTP', log_line)
    return match.group(1) if match else None

def extract_ip_from_log(log_line):
    return log_line.split(" ")[0]

def block_ip(ip):
    if ip == "127.0.0.1":
        print("⚠ Skipping localhost block\n")
        return

    try:
        with open(BLOCKED_IP_FILE, "r") as f:
            content = f.read()
    except:
        content = ""

    if f"deny {ip};" in content:
        return

    with open(BLOCKED_IP_FILE, "a") as f:
        f.write(f"deny {ip};\n")

    subprocess.run([NGINX_EXE, "-s", "reload"], cwd=r"D:/nginx/nginx-1.29.5")

    print(f"🚫 IP BLOCKED: {ip}\n")

def monitor_log():
    with open(LOG_FILE, "r", encoding="utf-8", errors="ignore") as file:
        file.seek(0, 2)  # 🔥 start from end

        while True:
            line = file.readline()

            if not line:
                time.sleep(1)
                continue

            metrics = load_metrics()

            uri = extract_uri_from_log(line)
            if not uri:
                continue

            ip = extract_ip_from_log(line)
            decoded_uri = unquote(uri)

            print(f"\nIncoming Request from {ip}")
            print("Decoded URI:", decoded_uri)

            metrics["total_requests"] += 1

            vectorized = tokenizer.process_batch([decoded_uri])
            prediction = model.predict(vectorized, verbose=0)[0][0]

            print("Prediction Score:", prediction)

            if prediction > PREDICTION_THRESHOLD:
                print("⚠ MALICIOUS DETECTED")

                metrics["malicious_requests"] += 1
                attack_counter[ip] += 1

                if ip not in metrics["ip_counter"]:
                    metrics["ip_counter"][ip] = 0
                metrics["ip_counter"][ip] += 1

                if attack_counter[ip] >= ATTACK_THRESHOLD and ip not in alerted_ips:
                    print("🔥 HIGH-RISK IP DETECTED")

                    block_ip(ip)
                    send_alert(ip, decoded_uri, prediction)

                    alerted_ips.add(ip)
                    attack_counter[ip] = 0
            else:
                metrics["normal_requests"] += 1

            save_metrics(metrics)

if __name__ == "__main__":
    monitor_log()
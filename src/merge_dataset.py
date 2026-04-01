import pandas as pd
import random

BENIGN_FILE = "data/raw/benign_requests.txt"
SQLI_FILE = "data/raw/sqli_requests.txt"
XSS_FILE = "data/raw/xss_requests.txt"

OUTPUT_FILE = "data/nginx_attack_dataset.csv"

TARGET_ATTACK_COUNT = 50000   # Balance with benign


def read_lines(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return [line.strip() for line in f if line.strip()]


def merge():
    benign = read_lines(BENIGN_FILE)
    sqli = read_lines(SQLI_FILE)
    xss = read_lines(XSS_FILE)

    malicious_raw = sqli + xss

    if len(malicious_raw) == 0:
        print("❌ No malicious payloads found.")
        return

    # Expand malicious samples to balance dataset
    malicious = []
    while len(malicious) < TARGET_ATTACK_COUNT:
        malicious.append(random.choice(malicious_raw))

    data = []

    # Add benign samples
    for req in benign:
        data.append([req, 0])

    # Add malicious samples
    for req in malicious:
        data.append([req, 1])

    random.shuffle(data)

    df = pd.DataFrame(data, columns=["request", "label"])
    df.to_csv(OUTPUT_FILE, index=False)

    print("✅ Final dataset created.")
    print(df["label"].value_counts())


if __name__ == "__main__":
    merge()

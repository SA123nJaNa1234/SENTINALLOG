import random

INPUT_FILE = "data/raw/xss_raw.txt"
OUTPUT_FILE = "data/xss_requests.txt"

BASE_PATHS = [
    "/search?q=",
    "/profile?name=",
    "/comment?text=",
    "/review?message=",
    "/api/data?input="
]

def convert():
    with open(INPUT_FILE, "r", encoding="utf-8", errors="ignore") as f:
        payloads = f.readlines()

    clean_payloads = [p.strip() for p in payloads if p.strip()]

    requests = []

    for payload in clean_payloads:
        base = random.choice(BASE_PATHS)
        requests.append(base + payload)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for req in requests:
            f.write(req + "\n")

    print(f"✅ Converted {len(requests)} XSS payloads into Nginx-style requests.")


if __name__ == "__main__":
    convert()

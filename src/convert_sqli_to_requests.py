import random

INPUT_FILE = "data/raw/sqli_raw.txt"
OUTPUT_FILE = "data/processed/sqli_requests.txt"

BASE_PATHS = [
    "/search?q=",
    "/login?user=",
    "/product?id=",
    "/admin?id=",
    "/api/data?query="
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

    print(f"✅ Converted {len(requests)} SQLi payloads into Nginx-style requests.")


if __name__ == "__main__":
    convert()

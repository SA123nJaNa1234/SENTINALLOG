import random

OUTPUT_FILE = "data/benign_requests.txt"

PATHS = [
    "/home",
    "/products",
    "/search",
    "/login",
    "/profile",
    "/cart",
    "/api/user",
    "/contact",
    "/about",
    "/blog"
]

PARAMS = ["id", "page", "q", "category", "user", "item"]

def generate(n=50000):
    requests = []
    
    for _ in range(n):
        path = random.choice(PATHS)
        param = random.choice(PARAMS)
        value = random.randint(1, 1000)
        
        req = f"{path}?{param}={value}"
        requests.append(req)

    with open(OUTPUT_FILE, "w") as f:
        for r in requests:
            f.write(r + "\n")

    print(f"✅ Generated {len(requests)} benign requests.")


if __name__ == "__main__":
    generate()

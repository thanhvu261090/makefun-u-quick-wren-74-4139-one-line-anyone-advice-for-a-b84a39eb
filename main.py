import os

ENTRY = "Start over by finishing one small honest thing today, and let that single win carry tomorrow's courage."

def main():
    # Gate: exactly one sentence, 1-120 characters, plain actionable advice.
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit(f"entry length {len(ENTRY)} is outside 1-120 characters")
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()

import os

# One-line pitch writer: puts a single sales line into the output file.

LINE = "Running shoes for sloths — extra grip, zero rush, and a 10-year sole warranty. Only $59 — order now, delivered sometime next year."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

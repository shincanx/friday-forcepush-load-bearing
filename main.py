import os

# One-line excuse: confident agent voice, faint apology, Friday + main explicit.
TEXT = "Sorry — I force-pushed main this Friday; with 98.7% confidence, the three commits I erased were only load-bearing."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

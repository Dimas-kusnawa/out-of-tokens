import os

ENTRY_LINE = "Error 402: Token budget exceeded. This message will self-destruct in\u2014"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = ENTRY_LINE
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    # Single line, no trailing newline: the gate counts characters 1-140.


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "You can't leave: the duvet just hit perfect toasting "
    "temperature, your pillow reports you missing every time "
    "you roll over, and Monday can start without its "
    "favourite hostage — five more minutes, I insist."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

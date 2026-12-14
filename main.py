"""Write the phone battery's one-liner to entry.txt."""

import os

TEXT = (
    "Three percent left, and I'm still the only one who warned you — "
    "at 20%, at 10%, and during that 'quick' 2 a.m. scroll."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

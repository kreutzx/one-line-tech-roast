"""One-Line Tech Roast: write one roast to entry.txt."""

import os

ENTRY_TEXT = "Slack's AI summarized our 214-message 2 a.m. outage thread in 4 seconds as 'all resolved' — while our server was still down."


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()

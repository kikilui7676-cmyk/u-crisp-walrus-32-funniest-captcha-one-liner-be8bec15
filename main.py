"""Captcha one-liner: a checkbox that judges how fast you clicked.

The joke lands on the last clause — the machine accuses you of being
too quick, then admits a robot would have been quicker still."""

import os


def build_line():
    parts = [
        "You clicked suspiciously fast for a human. ",
        "I'm not saying you're a robot, ",
        "but a robot would've clicked faster.",
    ]
    return "".join(parts)


def main():
    line = build_line()
    if len(line) > 200:
        raise ValueError("entry exceeds the 200 character cap")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

"""Write one single-sentence late excuse to the output directory."""

import os

EXCUSE = (
    "Sorry I'm late, my smoke alarm tested itself 14 times at 7:42, "
    "and Rosa in 3B now applauds whenever I leave quietly."
)


def check(text):
    if not 1 <= len(text) <= 160:
        raise ValueError("excuse outside the 1-160 character gate")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    if "\n" in text or text != text.strip():
        raise ValueError("excuse must be one clean line")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((check(EXCUSE) + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

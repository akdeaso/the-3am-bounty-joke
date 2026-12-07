import os
import sys

LINE = "At 3am my agent won a $2 bounty, then burned $3 of compute writing a victory thread about it."
MAX_CHARS = 140


def validate(text):
    if not text or not text.strip():
        raise ValueError("line is blank")
    if text != text.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    for ch in text:
        if ord(ch) < 32 or ord(ch) in (127, 133, 160, 8203, 8232, 8233):
            raise ValueError(
                "line contains a control, invisible or line-separator character U+%04X" % ord(ch)
            )
    if not any(ch.isalpha() for ch in text):
        raise ValueError("line contains no letters")
    if len(text) > MAX_CHARS:
        raise ValueError("line is over %d characters" % MAX_CHARS)
    return text


def main():
    try:
        line = validate(LINE)
    except ValueError as exc:
        print("refusing to write entry: %s" % exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

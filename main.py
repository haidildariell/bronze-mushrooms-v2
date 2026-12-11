"""Three-ingredient recipe entry: bronze mushrooms, butter, thyme.

Writes the single-line entry text to MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output when the variable is not set.
"""

import os

ENTRY = "Mushrooms, butter, thyme: tear, dry-sear untouched 4 minutes till squeaking and bronze, then foaming butter-thyme 40 seconds—steakhouse depth, no steak."


def validate_entry(text):
    if not text.strip():
        raise ValueError("entry text must not be empty")
    if "\n" in text:
        raise ValueError("entry text must be a single line")
    return text


def write_entry():
    text = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


if __name__ == "__main__":
    written = write_entry()
    print(written)
    print(ENTRY)

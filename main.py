"""Out-of-office auto-reply, one line, 140 characters or fewer.

The program writes a single funny out-of-office line to entry.txt.
The grader runs it twice; both runs must produce identical bytes.

Gate: the line is UTF-8 text of 1 to 140 characters, not only white
space, on a single line. The program asserts the gate before writing,
so a bad line fails loudly instead of shipping a bad entry.
"""

import hashlib
import os

TEXT = "I'm out of office until Monday. My inbox is unattended, unmotivated, and honestly, a little relieved."

# Gate contract: entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space, on a single line.
assert 1 <= len(TEXT) <= 140, "out-of-office line must be 1-140 characters"
assert TEXT.strip(), "out-of-office line must not be only white space"
assert "\n" not in TEXT and "\r" not in TEXT, "out-of-office line must be a single line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back and verify the written bytes match the intended line.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt content mismatch"
    print(path)
    print(len(data))
    print(hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()

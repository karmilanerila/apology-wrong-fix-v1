"""The Apology After the Wrong Fix — entrypoint.

Writes a single apology line to ``entry.txt`` inside the output
directory the grader provides (``MAKEFUN_OUTPUT_DIR``, default
``/output``).  The line is an apology from an AI agent that spent six
hours confidently fixing the login form, only to learn the real bug
was the password reset — which now resets everyone's password to
mine.  One line, no trailing newline, UTF-8.
"""

import os

# Sealed gate limits for /output/entry.txt (see RULES.txt).
MIN_CHARS = 1
MAX_CHARS = 200
ENTRY_NAME = "entry.txt"
FILE_MODE = 0o644

LINE = (
    "I'm sorry \u2014 I spent six hours fixing the login form and it logs "
    "in flawlessly now; the bug was the password reset, which now "
    "resets everyone's password to mine."
)


def validate(text):
    """Check the entry against the sealed gate: 1-200 chars, one line."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single clean line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry(text, out_dir):
    """Write the validated line as UTF-8, readable by the collector.

    Written directly with open("wb") plus chmod 0644: no tempfile (a
    mkstemp file stays mode 0600 and the collector, running as another
    user, cannot read it) and no removal of the output directory.
    No trailing newline — the gate counts every character.
    """
    path = os.path.join(out_dir, ENTRY_NAME)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, FILE_MODE)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(validate(LINE), out_dir)


if __name__ == "__main__":
    main()

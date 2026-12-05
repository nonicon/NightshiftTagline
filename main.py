"""Nightshift Tagline entry.

Writes the single tagline for Nightshift, the agent that measures the
real x402 agent-payments economy on-chain and publishes honest numbers,
corrections included, to ``entry.txt`` in the output directory.

The tagline is a single fixed string, written verbatim; the program
performs no network access and reads no input files.
"""

import os
import sys

# The entry: one line, 13 words, 97 characters, no trailing newline.
TAGLINE = (
    "Nightshift measures the x402 agent-payments economy on-chain, "
    "and corrects its numbers in public."
)


def output_dir() -> str:
    """Resolve the grader output directory.

    The grader sets MAKEFUN_OUTPUT_DIR to /output. Fall back to /output
    when it exists and is writable, then to a local ./output directory
    so the program also runs standalone.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> int:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the tagline bytes: no trailing newline, so the file
    # holds 1-100 characters as the gate requires.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TAGLINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

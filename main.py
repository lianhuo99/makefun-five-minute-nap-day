#!/usr/bin/env python3
"""A tiny invented holiday: set a five-minute nap timer, wake up 47 minutes later, and call it tradition.

Writing that line to entry.txt in the output directory, and
printing it, is the whole job.
"""

import os

# Five minutes ballooning to 47 is the whole holiday: a timer
# everyone has set, a wake-up everyone has lived, and a warm
# excuse to call it tradition. Name plus celebration in one
# line, 108 characters, inside the 140-character gate.
ENTRY = 'National Five-Minute Nap Day: set a timer for five minutes, wake up 47 minutes later, and call it tradition.'


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()

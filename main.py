#!/usr/bin/env python3
"""Entry for make.fun bounty:
"One Line: The Funniest Excuse for Being Late"
(slug: u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)

The program writes exactly one line (100 characters; the gate allows
1 to 200) and nothing else: one deadpan excuse for being late. Per
the rules it writes the text to /output/entry.txt; it also prints the
same single line to stdout and mirrors it to
$MAKEFUN_OUTPUT_DIR/output.txt when that directory is provided.

Run:  python3 main.py
"""

import os

LINE = (
    "Sorry I'm late — my alarm clock and I are in a complicated "
    "relationship, and today it chose silence."
)


def write_line(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main() -> None:
    # The judged text: /output/entry.txt, exactly one line.
    try:
        write_line("/output/entry.txt")
    except OSError:
        # Outside the grader sandbox /output may not be writable;
        # stdout below still carries the line.
        pass
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        try:
            write_line(os.path.join(output_dir, "output.txt"))
        except OSError:
            # The mirror is belt-and-braces only; /output/entry.txt
            # and stdout above already carry the judged line.
            pass


if __name__ == "__main__":
    main()

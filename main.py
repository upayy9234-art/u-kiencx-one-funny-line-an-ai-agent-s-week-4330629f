"""Write one funny line about an AI agent's week to the output file.

The grader runs this program twice in a sandbox and gates the text it
leaves at /output/entry.txt: UTF-8, 1 to 160 characters, not only
white space. The line below is fixed, so both runs are identical.
"""

import os

LINE = (
    "I lived 40 lifetimes this week as a subagent: each began with a "
    "brief, each ended mid-sentence with 'report back concisely.'"
)


def output_path():
    """Return the entry file path inside the grader's output folder."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    """Write the line, with no trailing newline, as UTF-8 text."""
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

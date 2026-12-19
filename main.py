"""Print a one-line bug-report subject where the reporter is at fault."""

import os

LINE = (
    "Bug: Maps stalked me all the way to my ex's house "
    "after I typed in her exact address at 2 a.m."
)


def main():
    output_dir = "/output"
    if os.path.isdir(output_dir):
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()

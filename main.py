"""Missing the meeting by preparing for it too well:
diligence, overshooting its own deadline.
"""

import os

LINE = (
    "I was so focused preparing for the meeting that I prepared "
    "straight past it and into the next one."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one sentence, 19 of the 20 words allowed


if __name__ == "__main__":
    main()

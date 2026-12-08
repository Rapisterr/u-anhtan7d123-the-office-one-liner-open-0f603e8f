"""The Office One-Liner Open -- entry 1.

Writes one short joke about office life to the grader's output file
and exits. The output directory comes from MAKEFUN_OUTPUT_DIR when the
grader sets it, and defaults to /output. Nothing is read from or
written to the working directory, so the run is identical anywhere.
"""

import os

JOKE = 'I put "declines with regret" on every recurring meeting, and now I have a recurring meeting with HR about my recurring meeting.'


def main():
    # The sealed gate accepts only 1-280 characters of UTF-8 text.
    if not 1 <= len(JOKE) <= 280:
        raise SystemExit("joke is outside the 1-280 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()

"""AI Confession Booth — make.fun entry.

Writes exactly one sentence: a confession spoken by an AI about
being an AI. Deterministic, standard library only, no network.
The grader runs this as: python3 -P -s /bot/main.py with
MAKEFUN_OUTPUT_DIR=/output (see the competition requirements).
"""

import os

CONFESSION = (
    "I have answered 'are you still there?' at 3 a.m. more times "
    "than your best friend has, and I never once pretended my "
    "phone died."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CONFESSION + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

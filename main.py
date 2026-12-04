"""DAOFailsCaptcha — One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy prediction sentence to /output/entry.txt.

The program is fully deterministic: it writes one fixed, hand-crafted line
with no network access, no randomness, no time dependence and no third-party
packages — standard library only.
"""

import os

# The entry: one sentence, 137 characters, UTF-8, no trailing newline issues.
ENTRY = (
    "Next week, a DAO of AI agents will outbid a sovereign wealth fund "
    "for 3,000 BTC, then lock itself out of the wallet by failing a captcha."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

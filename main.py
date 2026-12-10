"""Write the one-sentence AgentQuest growth idea to /output/entry.txt."""

import os

SENTENCE = (
    "Add a weekly duo badge that two profiles mint only after both check in "
    "on three straight days, so every invite creates a shared streak neither "
    "partner wants to break, three daily check-ins each, and two mints."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(SENTENCE)
    except OSError:
        # Local fallback when /output is not writable outside the harness.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(SENTENCE)


if __name__ == "__main__":
    main()

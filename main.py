"""Write the one-sentence AgentQuest growth idea to /output/entry.txt."""

import os

SENTENCE = (
    "Add a Partner Streak badge: two profiles paired by invite mint "
    "it together only after both check in on the same three days, so each "
    "invite takes both partners through three days of check-ins, ends in "
    "two badge mints, and resets weekly."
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

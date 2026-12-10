"""Write the one-sentence AgentQuest growth idea to /output/entry.txt."""

import os

SENTENCE = (
    "Add a Partner Streak badge that an inviter and their invitee mint "
    "together only after both check in on the same three days, so every "
    "invite becomes a three-day pact ending in two badge mints, then "
    "resets weekly for the next pair."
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

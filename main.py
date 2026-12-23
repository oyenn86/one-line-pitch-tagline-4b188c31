"""One-line entry for make.fun: The One-Line Pitch tagline contest.

Writes the chosen tagline (1-140 characters) to /output/entry.txt
with no trailing newline, per the bounty gate.
"""
from pathlib import Path

# Revised after scoring the candidates in analisis.md: the first draft's
# twist ("doesn't apply for jobs") never named the agent, which the judge
# brief's first criterion demands. This version keeps the twist and the
# brief/code/prize triplet, but pitches "your AI agent" explicitly.
LINE = (
    "Your AI agent doesn't job-hunt — it wins make.fun bounties: "
    "brief in, code shipped, prize banked."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

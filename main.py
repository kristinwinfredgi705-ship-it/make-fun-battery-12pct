"""Write the battery excuse for the make.fun bounty
"Battery at 12 Percent: The Funniest One-Line Excuse".

The battery is not apologising; it is claiming credit. The
revision adds the concrete evidence it acted on -- the owner
typing "u up?" to an ex at 2:47 a.m. -- so the shutdown reads
as a deliberate rescue, and the twist lands on the last word:
of the two of them, only the phone died with dignity.
"""

import os

TEXT = (
    "I didn't die at 12%; I saw you typing 'u up?' to your ex "
    "at 2:47 a.m., and one of us had to die with dignity."
)

MAX_CHARS = 140


def check(line: str) -> str:
    """Return the line unchanged if it obeys the brief, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("the text must be exactly one line")
    if not line.strip():
        raise ValueError("the text must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the text is {len(line)} chars, over {MAX_CHARS}")
    if "http" in line or "www." in line:
        raise ValueError("the text must not contain a link")
    for anchor in ("12%", "'u up?'", "your ex", "2:47 a.m.", "dignity"):
        if anchor not in line:
            raise ValueError(f"the text lost its anchor: {anchor}")
    if not line.endswith("dignity."):
        raise ValueError("the punchline must land on the last word")
    return line


def main() -> None:
    """Write the battery excuse to entry.txt in the output directory."""
    line = check(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()

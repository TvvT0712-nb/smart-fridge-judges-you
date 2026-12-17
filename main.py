"""Smart fridge group-chat line: candidate scoring against the judge brief.

Brief order: premise (fourth 2 AM opening, group chat), punchline in the
final words, relatable 2 AM specificity, originality (no diet/respawn
cliches), clean family wording. Gate: 1-180 UTF-8 chars, one sentence.
"""

import os

CANDIDATES = [
    "Fourth visit since 2 AM: he stared at the leftovers, closed me gently, and whispered 'tomorrow' - to a lasagna.",
    "Update: 2 AM, fourth opening. He checked if the cake had 'settled.' It had. He has not.",
    "Fourth opening, 2 AM: he read my contents like emails, answered none, and left me on read.",
    "He has opened me four times since 2 AM just to stand in my light like it is a tiny sunrise he can eat.",
    "2 AM report: opened four times, took nothing, apologized to the pickles. We are all worried.",
    "Fourth time tonight he has opened me, sighed at the vegetables, and chosen the cheese like it owed him money.",
    "He keeps opening me at 2 AM hoping new food has respawned. Sir, this is a fridge, not a video game.",
    "Door opened 4 times since 2 AM. Same man, same stare, same untouched salad. I now charge rent in light.",
]

CLICHES = ("respawn", "video game", "salad", "diet", "gym", "calorie")
SPECIFIC = ("lasagna", "cake", "pickles", "cheese", "leftovers", "light", "emails", "whispered")


def score(line: str) -> float:
    low = line.lower()
    s = 0.0
    if "2 am" in low:
        s += 3
    if "fourth" in low or "four times" in low or "4 times" in low:
        s += 3
    s += sum(1.2 for w in SPECIFIC if w in low)
    s -= sum(2.5 for w in CLICHES if w in low)
    # Punchline timing: short final clause after last comma/period turn.
    tail = line.rsplit(",", 1)[-1].strip()
    if 2 <= len(tail.split()) <= 6:
        s += 2
    if 80 <= len(line) <= 150:
        s += 1.5
    if line.count(".") + line.count(":") <= 3:
        s += 0.5
    return s


def main() -> None:
    line = max(CANDIDATES, key=score)
    assert 1 <= len(line) <= 180
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()

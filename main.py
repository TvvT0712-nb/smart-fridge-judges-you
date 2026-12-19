"""What your smart fridge judges you for at 2 AM.

One judged line, 1-180 chars: fourth 2 AM opening, group-chat voice,
punchline in the final words, relatable specificity, clean.

How the winner was reached (full log condensed in NOTES.md): the
neighbour band (ranks 111-121) ran single mechanisms -- specific food
plus absurd object, "didn't count" accounting, raccoon -- and barely
used the smart premise or the group chat.  Thirty-six reverse rounds
then kept killing the current winner for a named flaw: camera-photo
snitching is the obvious smart move, label-reading is passive, a
calendar invite bills nobody tonight, a sticky note on the camera
never enters an interior food list.  The surviving mechanism is a
cover-up that broadcasts itself: he unplugs the fridge to hide, and
the documented power-outage alert reaches everyone's phones tonight.
The group chat stops being an audience and becomes the recipients;
the laugh word ("phones") is literally last.

This module keeps a representative candidate pool -- the winner, the
strongest near misses, passive/diluted control variants, and early
stacks -- and scores every line against the winning criteria, so the
choice is reproducible rather than asserted.
"""

import os

# --- Candidate pool -------------------------------------------------
# Winner first for readability; scoring, not position, decides.

CANDIDATES = [
    # Round 36 winner: cover-up broadcasts itself.
    "Update: 2 AM, fourth opening — he unplugged me to hide the last tiramisu, fork in hand; group chat, the power-outage alert reached everyone's phones.",
    # Same mechanism, weaker forms: passive tail, diluted tail,
    # vaguer alert, no pictured fork.
    "Update: 2 AM, fourth opening — he unplugged me to hide the last tiramisu, fork in hand; group chat, everyone's phones were reached by the power-outage alert.",
    "Update: 2 AM, fourth opening — he unplugged me to hide the last tiramisu, fork in hand; group chat, the power-outage alert reached everyone's phones, sadly.",
    "Update: 2 AM, fourth opening — he unplugged me, ate the last tiramisu, fork in hand; group chat, my power-outage alert woke everyone's phones.",
    "Update: 2 AM, fourth opening — he switched off my Wi-Fi and ate the last tiramisu; group chat, the offline alert reached everyone's phones.",
    "Update: 2 AM, fourth opening — he unplugged me for privacy and ate the last tiramisu; group chat, privacy sent a notification.",
    # Strongest near misses from earlier rounds. Each was killed by
    # a named flaw (see NOTES.md), so each carries a demotion below.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, shared list synced: one emergency pie, quantity four.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, I've put 'pie' on the family calendar, weekly.",
    "Update: 2 AM, fourth opening — he whispered 'keep this brief' over the key lime pie, fork in hand; group chat, it's in tomorrow's Now Brief.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, the door alarm has learned his name.",
    "Update: 2 AM, fourth opening — he covered my camera with a sticky note and ate the last tiramisu; group chat, my food list now includes sticky notes.",
    "Update: 2 AM, fourth opening — he muted my door alert in the app, then ate the last tiramisu; group chat, the mute sent a notification.",
    "Update: 2 AM, fourth opening — he ate the leftover cheesecake in my light, crumbs on his chin; group chat, my inventory now lists him as leftovers.",
    "Update: 2 AM, fourth opening — he finished the cheesecake in my light, crumbs on his chin; group chat, I've turned on the child lock.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back onto my shelf, crumbs on his chin, so I ordered a replacement and told the group chat.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back onto my shelf like nothing happened, so I sent the camera photo to the group chat.",
    # Early stacks and single-mechanism controls.
    "Fourth opening, 2 AM: he whispered 'this stays between us' to a smart fridge with a camera, an app, and access to the group chat.",
    "Group chat update, 2 AM, fourth opening: he returned with a spoon, confirming the first three visits were research.",
    "Fourth opening, 2 AM: he hid the last slice behind the spinach, for protection, then rescued it eleven minutes later.",
    "He has opened me four times since 2 AM; the first three were 'just looking,' and the fourth arrived with a fork already in his hand.",
    "Update: 2 AM, fourth opening — he asked 'do I have tiramisu?' tiramisu on his chin; group chat, I said: had.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, then scanned the empty box for a quiet reorder; group chat, I ordered the family size.",
]

# --- Winning criteria, as scoring features --------------------------

SMART = ("power-outage alert", "offline alert", "notification",
         "shared list", "family calendar", "now brief", "door alarm",
         "food list", "inventory", "child lock", "ordered",
         "camera", "app", "scanner", "smart fridge")
SPECIFIC_FOOD = ("tiramisu", "key lime pie", "cheesecake", "spinach")
PICTURED = ("fork in hand", "crumbs on his chin", "empty dish",
            "tiramisu on his chin", "spoon")
# Saturated in the neighbour band / brief cliches.
SATURATED = ("raccoon", "lasagna", "didn't count", "respawn", "diet",
             "salad", "calorie", "gym", "video game")
# Mechanisms demoted by a later reverse round, with the reason kept
# next to the weight so the rubric stays auditable.
DEMOTIONS = (
    ("sticky note", -4.0),        # exterior cover-up, never listed
    ("muted my door alert", -4.0),  # muting notifies nobody
    ("now brief", -2.5),          # brand-specific, delayed payoff
    ("door alarm", -2.5),         # beeps, does not speak names
    ("child lock", -1.0),         # no connector, non-core feature
    ("lists him as leftovers", -1.5),  # category pun, nobody pays
    ("camera photo", -1.5),       # obvious smart move, saturated
    ("family size", -2.0),        # fridge cannot upsize or pay
)


def score_breakdown(line: str) -> dict:
    """Per-criterion points for one candidate; sums to score().

    Keeping the rubric as named components (instead of one running
    total) makes every reverse-round demotion auditable: a reader can
    see exactly which criterion a near miss loses on.
    """
    low = line.lower()
    parts = {}
    # Premise, stated fast: 2 AM + fourth opening.
    parts["premise"] = (3.0 if "2 am" in low else 0.0) + (
        3.0 if ("fourth" in low or "four times" in low) else 0.0)
    # Brief mechanisms the neighbour band underuses.
    parts["group_chat"] = 3.0 if "group chat" in low else 0.0
    parts["smart"] = 2.0 * min(2, sum(w in low for w in SMART))
    # Mature base: specific food + pictured shame detail.
    parts["specificity"] = 1.5 * min(
        2, sum(w in low for w in SPECIFIC_FOOD)) + (
        1.0 if any(w in low for w in PICTURED) else 0.0)
    # Saturated tropes.
    parts["saturated"] = -4.0 * sum(w in low for w in SATURATED)
    # Final mechanism: the cover-up itself broadcasts, tonight, to
    # the group chat's phones; laugh word literally last.
    parts["cover_up_broadcast"] = (
        4.5 if ("unplugged me to hide" in low
                and "power-outage alert" in low) else 0.0) + (
        2.0 if low.rstrip(".").endswith("everyone's phones") else 0.0)
    # A generic smart consequence still beats pure observation.
    parts["consequence"] = 1.0 if (
        "ordered" in low or "shared list" in low
        or "family calendar" in low) else 0.0
    # Demoted mechanisms (see table above).
    parts["demotions"] = sum(w for phrase, w in DEMOTIONS
                              if phrase in low)
    # Punchline timing: short final clause after the last turn.
    tail = line.replace("—", ",").replace(";", ",").rsplit(",", 1)[-1]
    parts["punchline_tail"] = 2.0 if 2 <= len(tail.split()) <= 7 else 0.0
    # Length sweet spot: room for two mechanisms, no sprawl.
    if 95 <= len(line) <= 155:
        parts["length"] = 1.5
    elif len(line) > 165:
        parts["length"] = -1.5
    else:
        parts["length"] = 0.0
    return parts


def score(line: str) -> float:
    """Score one candidate against the winning criteria."""
    return sum(score_breakdown(line).values())


def ranked() -> list:
    """All candidates, best first, as (score, line) pairs."""
    return sorted(((score(c), c) for c in CANDIDATES), reverse=True)


def validate_candidates(candidates=CANDIDATES) -> None:
    """Fail loudly on a pool that could not legally be submitted.

    Guards the harness gate (one line, 1-180 UTF-8 bytes) and the
    pool's own hygiene (no duplicates, no stray whitespace), so a
    future edit cannot silently crown an invalid or repeated line.
    """
    if not candidates:
        raise ValueError("candidate pool is empty")
    if len(set(candidates)) != len(candidates):
        raise ValueError("candidate pool contains duplicates")
    for line in candidates:
        if line != line.strip() or "\n" in line:
            raise ValueError(f"candidate is not one clean line: {line!r}")
        if not 1 <= len(line.encode("utf-8")) <= 180:
            raise ValueError(f"candidate outside 1-180 bytes: {line!r}")


def winner() -> str:
    """Return the highest-scoring candidate, after pool validation."""
    validate_candidates()
    return ranked()[0][1]


def main() -> None:
    line = winner()
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()

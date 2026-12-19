# Smart fridge — revision notes (condensed)

Slug: u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054
Harness: one line, 1-180 chars. Brief: fourth 2 AM opening, group-chat
voice, punchline in the final words, relatable specificity,
originality, clean.

## Prize-line estimate (before revising)

- Paid places 10, pool $2.00. Blind rounds: r1 rank 425/4416
  (score 623892), r2 rank 116/5108 (657089, win rate ~0.657).
- Neighbours at 111-121: specific food + absurd object, "didn't
  count" accounting (x2), raccoon (x3, saturated), lasagna (ours +
  rank 114, saturated). Local density ~122 points/rank.
- Estimated line: rank 10 needs win rate ~0.70-0.73; gap ~+0.05.
  A judged one-liner has no local grader, so the line cannot be
  locally proven — only expected win rate can be maximised. The
  counted entry was already out of paid, so revising was downside-free.
- Old line's flaws: tender not judgmental, no group chat, no smart
  feature, saturated lasagna, soft punch, opaque title.

## Winning criteria

1. Group-chat voice from the fridge; premise (2 AM, fourth) fast.
2. One specific food + one pictured shame behaviour.
3. The fridge actually judges — use the smart premise, which the
   neighbour band barely touches.
4. A consequence that lands tonight, on him; group chat as
   recipients, not mere audience.
5. Laugh word literally last; short final clause; 95-155 chars.
6. No saturated tropes: raccoon, lasagna, "didn't count",
   respawn/diet/salad cliches. Clean, one sentence.

## Reverse rounds, condensed (36 rounds)

Each round killed the current winner for a named flaw and changed
mechanism, not just wording: camera-photo snitch (obvious, saturated)
-> auto-order consequence -> "serves four" hinge (passive, inferential)
-> child lock (no connector) -> leftover inventory pun (nobody pays)
-> scanner subscription (contrived causality) -> Now Brief pun
(brand-specific, delayed) -> calendar invite (future, bureaucratic)
-> replacement owner (implausible) -> door alarm (beeps, no cost)
-> charge his card (unplanted, no payment authority) -> meal-plan
forks (bills the group) -> notify Mum (telegraphed) -> doorbell
(implausible addressee) -> opened a tab / job opening / checked-out
loan (metaphors, no bill) -> alert wakes house (fridge's own fault)
-> streak reset (diet cliche) -> diagnostics (label pun) -> AutoFill
alibi (brand feature) -> past-tense answer (grammar label) ->
announcement (vague) -> family size (cannot upsize/pay) -> edit
history / search history (implausible, delayed) -> "had" (nobody
pays) -> oven preheating (contrived tap) -> Sabbath mode (obscure)
-> muted alert (muting notifies nobody) -> auto-open (niche, staged)
-> sticky note (exterior cover-up never enters the food list).

Round 36 mechanism: the cover-up broadcasts itself. He unplugs the
fridge to hide; the documented power-outage alert (Whirlpool smart
refrigerator connectivity: text/email/app on power disconnect) reaches
everyone's phones tonight. Pictured fork, specific tiramisu, laugh
word "phones" last, 149 chars.

Winner (locked):
"Update: 2 AM, fourth opening — he unplugged me to hide the last
tiramisu, fork in hand; group chat, the power-outage alert reached
everyone's phones."

Suggested submission title: "He Unplugged Me; Everyone's Phones Know".

## Implementation

`main.py` keeps a representative pool (winner, near misses,
passive/diluted controls, early stacks) and scores each line against
the criteria above, with demoted mechanisms carrying their reasons.
`score_breakdown()` exposes per-criterion points; `validate_candidates()`
enforces the harness gate and pool hygiene before a winner is crowned.
Dependency-free; writes the winner to `$ENTRY_OUTPUT` or
`/output/entry.txt`. No network, no secrets, no eval/exec/shell.

## Verification

`python3 main.py` writes the locked winner; `python3 -m unittest -v`
covers the gate, brief, saturated tropes, winning margin, breakdown
sums, pool validation, determinism, and file output.

Still NOT locally proven in the prize line (no judge replica);
submission decision rests with the main agent.

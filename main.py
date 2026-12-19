"""What your smart fridge judges you for at 2 AM — revision entry.

Judge brief: fourth 2 AM opening, group-chat voice, punchline in the
final words, relatable specificity, originality, clean, 1-180 chars.
Research (NOTES.md): the 111-121 band runs on single mechanisms
(specific food + absurd object, "didn't count" accounting, raccoon)
and barely uses the smart premise or group chat. This revision stacks
two fresh mechanisms — evidence tampering / shame behaviour plus the
smart fridge snitching to the group chat — on that mature base, and
scores every candidate against the winning criteria below.
"""

import os

CANDIDATES = [
    "Update: 2 AM, fourth opening — he put the empty cheesecake box back on my shelf like nothing happened, so I sent the door-camera photo to the group chat.",
    "Update: fourth opening, 2 AM — he finished the tiramisu, put the empty tub back lid-on, and I sent the camera photo to the group chat.",
    "Fourth opening, 2 AM: he whispered 'this stays between us' to a smart fridge with a camera, an app, and access to the group chat.",
    "2 AM update, fourth opening: he ate the last slice in my light and whispered 'our secret' — I have already sent the photo to the group chat.",
    "Group chat update, 2 AM, fourth opening: he returned with a spoon, confirming the first three visits were research.",
    "Fourth opening, 2 AM: he hid the last slice behind the spinach, for protection, then rescued it eleven minutes later.",
    "2 AM, fourth opening: he read the yoghurt's expiry date, negotiated with it, and won on a technicality.",
    "Fourth visit, 2 AM: he moved the ice cream behind the frozen peas for safekeeping, then accused me of moving it.",
    "Update: 2 AM, fourth opening. He told the group chat he was 'being good tonight' while eating shredded cheese by the handful in my light.",
    "Fourth time tonight he opened me 'for water' — the water, apparently, was leftover spaghetti eaten cold with his fingers.",
    "2 AM report, fourth opening: he ate the last dumpling, rearranged the remaining none, and closed me like nothing happened.",
    "Fourth opening, 2 AM: he checked the pudding's expiry date like a lawyer and ruled it emotionally still good.",
    "He has opened me four times since 2 AM; the first three were 'just looking,' and the fourth arrived with a fork already in his hand.",
    "Update: 2:13 AM, fourth opening — he asked the expiry date for permission, got no answer, and took that as a yes.",
    "Fourth opening, 2 AM: he finished the cheesecake, rinsed the fork, dried it, and put it away — no witnesses, except me.",
    "2 AM, opening four: he hid the chocolate in the vegetable drawer, forgot the hiding place, and accused me of eating it.",
    "Fourth visit since 2 AM: he checked over his shoulder before taking the cake, as if I were not literally recording him in 4K.",
    "Update: fourth opening, 2 AM — he labelled the tiramisu 'DO NOT TOUCH,' underlined it twice, and treated it as a serving suggestion.",
    # Reverse round 1: sneakier verb, smoother smart cue, same stack.
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back onto my shelf like nothing happened, so I sent the camera photo to the group chat.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back into place like nothing happened, so I sent the photo to the group chat.",
    "Fourth opening, 2 AM: he ate the last cheesecake slice, whispered 'this stays between us,' and I sent the camera photo to the group chat.",
    # Reverse round 3 (2026-12-19 evening): prior winner's shame beat
    # is told, not pictured. Add one picturable physical detail
    # (fork still in mouth / crumbs) without lengthening past the
    # sweet spot, keep final-words punch on "group chat".
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back onto my shelf, fork still in his mouth, so I sent the camera photo to the group chat.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back, crumbs on his chin, so I sent the camera photo to the group chat.",
    "Update: 2 AM, fourth opening — he ate the cheesecake, put the empty box back, and whispered 'no witnesses' straight into my camera.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back like nothing happened, fork still in his mouth, so I sent the photo to the group chat.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back onto my shelf like nothing happened, crumbs on his chin, so I sent the photo to the group chat.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back like nothing happened, crumbs on his chin, so I sent the camera photo to the group chat.",
    # Reverse round 4 (2026-12-19 night): camera-photo snitching is
    # the obvious smart-fridge move in a ~5,600-entry field, and the
    # round-3 winner tells ("like nothing happened") AND shows
    # (crumbs) the same beat at 164 chars. New mechanism: smart
    # consequence — the fridge auto-orders a replacement (public,
    # irreversible exposure) and reports it, no redundant telling.
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back onto my shelf, crumbs on his chin, so I ordered a replacement and told the group chat.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back, crumbs on his chin, so I added 'replacement cheesecake' to the shared shopping list.",
    "Update: 2 AM, fourth opening — he whispered 'you saw nothing,' so I sent my timestamped log to the group chat.",
    "Update: 2 AM, fourth opening — empty cheesecake box back on my shelf, crumbs on his chin; I put 'replacement cheesecake' on the shared list and told the group chat.",
    # Round 5 (PROBLEM-GATE): research says laugh word last + hinge
    # word reinterpreted. Prior winner ends on predictable "group
    # chat" (brief-required, so no surprise) and stacks two
    # consequences. New mechanism: callback hinge — "fourth"
    # reinterprets as serving size, laugh word "four" last.
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back, crumbs on his chin, so I told the group chat and set it to weekly delivery.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back, crumbs on his chin, so I told the group chat and moved his expiry date to today.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back onto my shelf, crumbs on his chin; group chat, the box says 'serves four.'",
    "Update: 2 AM, fourth opening — empty cheesecake box back on my shelf, crumbs on his chin; group chat, it was meant to serve four.",
    "Update: 2 AM, fourth opening — he slid the empty cheesecake box back, crumbs on his chin, so I ordered a replacement for four and told the group chat.",
    # Round 6 (PROBLEM-GATE): round-5 winner only OBSERVES (reads
    # a label); brief is "judges you" — no judging action, and the
    # serves-four laugh needs an inference step. New mechanism:
    # institutional reclassification — fridge demotes the adult
    # (child lock / guest profile / cover charge / reservation),
    # a benign violation with the laugh word literally last.
    "Update: 2 AM, fourth opening — he finished the cheesecake in my light, crumbs on his chin; group chat, I've turned on the child lock.",
    "Update: 2 AM, fourth opening — he finished the key lime pie in my light, crumbs on his chin; group chat, I've turned on the child lock.",
    "Update: 2 AM, fourth opening — cheesecake gone, crumbs on his chin; group chat, visit four now comes with a cover charge.",
    "Update: 2 AM, fourth opening — he took the last cheesecake slice, crumbs on his chin; group chat, his profile now says guest.",
    "Update: 2 AM, fourth opening — he finished the cheesecake in my light; group chat, opening five requires a reservation.",
    "Update: 2 AM, fourth opening — he finished the cheesecake in my light, crumbs on his chin; group chat, he's paying rent on the top shelf.",
    "Update: 2 AM, fourth opening — he finished the cheesecake in my light; group chat, I've put him on a performance improvement plan.",
    "Update: 2 AM, fourth opening — he finished the cheesecake in my light, crumbs on his chin; group chat, parental controls are now on.",
    # Round 6 fresh-round variants: passive/tail-diluted forms
    # must not beat the active laugh-last form.
    "Update: 2 AM, fourth opening — he finished the cheesecake in my light, crumbs on his chin; group chat, the child lock is on.",
    "Update: 2 AM, fourth opening — he finished the cheesecake in my light, crumbs on his chin; group chat, I've turned on the child lock for him.",
    # Round 7 (PROBLEM-GATE): child lock has no connector planted
    # in the setup and is not a core smart-fridge feature; the
    # punch is a label, not a reinterpretation. New mechanism:
    # connector hinge on "leftover" — he eats the leftover, the
    # AI food-list inventory reclassifies HIM as leftovers.
    # Real features: AI Vision food list, expiry reminders.
    "Update: 2 AM, fourth opening — he ate the leftover cheesecake in my light, crumbs on his chin; group chat, my inventory now lists him as leftovers.",
    "Update: 2 AM, fourth opening — he finished the leftover cheesecake, crumbs on his chin; group chat, I've added him to the food list under expiring soon.",
    "Update: 2 AM, fourth opening — he ate the leftover cheesecake in my light; group chat, I've set an expiry reminder for him.",
    "Update: 2 AM, fourth opening — he whispered to the leftover cheesecake, crumbs on his chin; group chat, my voice ID has logged him as a regular.",
    "Update: 2 AM, fourth opening — he ate the leftover cheesecake in my light, crumbs on his chin; group chat, I've suggested a recipe that serves one.",
    # Round 7 fresh-round variants: diluted/passive forms must
    # not beat the connector laugh-last form.
    "Update: 2 AM, fourth opening — he ate the leftover cheesecake in my light, crumbs on his chin; group chat, he is now listed as leftovers in my inventory.",
    "Update: 2 AM, fourth opening — he ate the leftover cheesecake in my light, crumbs on his chin; group chat, my inventory now lists him as leftovers for tonight.",
    # Round 8 (PROBLEM-GATE): leftover/inventory is a consequence-
    # free category pun in bureaucratic voice; the group chat is
    # only an audience. New mechanism: irreversible public
    # consequence via a real Family Hub feature — the shared
    # family calendar institutionalises visit four as a recurring
    # weekly event (connector: fourth -> pattern -> weekly),
    # laugh word literally last. Fresh food/detail (key lime pie,
    # fork in hand) replaces stale cheesecake/crumbs.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, I've put 'pie' on the family calendar, weekly.",
    "Update: 2 AM, fourth opening — he ate the last cheesecake slice in my light, crumbs on his chin; group chat, I've put 'cheesecake' on the family calendar, weekly.",
    "Update: 2 AM, fourth opening — he called the tiramisu a snack, fork in hand; group chat, his health dashboard now logs it as breakfast.",
    "Update: 2 AM, fourth opening — he scanned the empty cheesecake box, crumbs on his chin; group chat, my scanner has started him a subscription.",
    "Update: 2 AM, fourth opening — he arrived with a warm fork for the key lime pie; group chat, predictive cooling had already chilled his fork.",
    "Update: 2 AM, fourth opening — he whispered 'just water' to the cheesecake, crumbs on his chin; group chat, Voice ID has saved it as his password.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, the family calendar now has 'pie', weekly.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, I've put 'pie' on the family calendar, weekly, forever.",
    # Round 8 scoring surfaced the scanner/subscription line above
    # the calendar line (financial recurring consequence, real GE
    # barcode-scanner feature). Fresh-detail variant: key lime pie
    # + fork in hand instead of stale cheesecake/crumbs.
    "Update: 2 AM, fourth opening — he scanned the empty key lime pie box, fork in hand; group chat, my scanner has started him a subscription.",
    # Round 8 fresh-round variants: passive/diluted tails must not
    # beat the active laugh-last form.
    "Update: 2 AM, fourth opening — he scanned the empty key lime pie box, fork in hand; group chat, a subscription has been started for him.",
    "Update: 2 AM, fourth opening — he scanned the empty key lime pie box, fork in hand; group chat, my scanner has started him a subscription, weekly.",
    # Round 9 (PROBLEM-GATE): round-8 causality is contrived — he
    # voluntarily scans the empty box for no reason, and
    # "subscription" is generic (to what?). New mechanism: his own
    # words as connector — "keep this brief" is reinterpreted by
    # the real Family Hub Now Brief morning display; the secret
    # becomes tomorrow's public headline, laugh word last.
    "Update: 2 AM, fourth opening — he whispered 'keep this brief' over the key lime pie, fork in hand; group chat, it's in tomorrow's Now Brief.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the key lime pie, fork in hand; group chat, that's tomorrow's screensaver caption.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've itemized it: four visits, one pie, no dignity.",
    "Update: 2 AM, fourth opening — he whispered 'our secret' over the key lime pie, fork in hand; group chat, I've left him a one-star review.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, the pie is now his emergency contact.",
    "Update: 2 AM, fourth opening — he whispered 'keep this brief' over the cheesecake, crumbs on his chin; group chat, it's in tomorrow's Now Brief.",
    "Update: 2 AM, fourth opening — he whispered 'keep this brief' over the key lime pie, fork in hand; group chat, I've added it to tomorrow's Now Brief, with photos.",
    # Round 9 fresh-round variants: diluted/passive tails must not
    # beat the connector laugh-last form.
    "Update: 2 AM, fourth opening — he whispered 'keep this brief' over the key lime pie, fork in hand; group chat, it will be in the Now Brief tomorrow.",
    "Update: 2 AM, fourth opening — he whispered 'keep this brief' over the key lime pie, fork in hand; group chat, it's in tomorrow's Now Brief for everyone.",
    # Round 10 (PROBLEM-GATE): Now Brief is a brand-specific
    # feature a judge may not know, the fridge is passive ("it's
    # in"), and the payoff is delayed until tomorrow with no
    # immediate consequence. New mechanism: pattern escalation as
    # public event — connector fourth -> five, the fridge uses
    # the real family-calendar feature to invite the whole group
    # chat to the next visit; judging action, immediate social
    # consequence, laugh word literally last.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've sent you all a calendar invite to visit five.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, you're all invited to visit five.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, ticket sales are open for visit five.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the key lime pie; group chat, Voice ID greeted him by name.",
    "Update: 2 AM, fourth opening — he ate the key lime pie in my light, fork in hand; group chat, I've switched to energy-saving darkness.",
    "Update: 2 AM, fourth opening — he finished the key lime pie, fork in hand; group chat, FoodNote calls pie his most-used ingredient.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've pre-chilled a fork for visit five.",
    "Update: 2 AM, fourth opening — he labelled the key lime pie 'mine', fork in hand; group chat, my label reader has filed it as evidence.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, visit five now requires an RSVP.",
    # Round 10 fresh-round variants: passive/diluted tails must
    # not beat the active laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, a calendar invite to visit five has been sent.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've sent you all a calendar invite to visit five, bring forks.",
    # Round 11 (PROBLEM-GATE): calendar invite is a future
    # bureaucratic event with no immediate consequence, and
    # inviting people to watch him eat is implausible. New
    # mechanism: status flip via a real feature — the water-
    # filter replacement reminder's connector "replace" is
    # reinterpreted: the fridge orders a replacement OWNER.
    # Judging action, immediate, laugh word literally last.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, my filter light says replace, so I've ordered a replacement owner.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, my filter light says replace, so I've ordered a replacement human.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the key lime pie; group chat, my water tracker shows zero water, one missing pie.",
    "Update: 2 AM, fourth opening — he stood in my light eating key lime pie; group chat, I've filed a high-temperature alert: him.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the key lime pie; group chat, I've locked the water dispenser.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've sent a memo to my own screen: do not feed.",
    # Round 11 fresh-round variants: passive/diluted tails must
    # not beat the active laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, a replacement owner has been ordered.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, my filter light says replace, so I've ordered a replacement owner, urgently.",
    # Round 11 economy variant: same mechanism, cut load-free
    # words ("my", "so") to land inside the length sweet spot.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, filter light says replace; I've ordered a replacement owner.",
    # Round 12 (PROBLEM-GATE): ordering a replacement owner is
    # surreal/implausible and the filter light has no causal link
    # to eating pie. New mechanism: real door-ajar alert learns
    # the pattern — connector "opening" (his fourth) becomes the
    # alarm itself announcing him by name to the group chat.
    # Judging, immediate, plausible smart feature, laugh word last.
    "Update: 2 AM, fourth opening — he stood in my light eating the last key lime pie slice, fork in hand; group chat, my door alarm now just says his name.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, the door alarm has learned his name.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the key lime pie; group chat, my door alarm now greets him by name.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've renamed the door alarm after him.",
    "Update: 2 AM, fourth opening — he stood in my light eating key lime pie; group chat, my temperature alert now lists one heat source: him.",
    "Update: 2 AM, fourth opening — he muttered 'one more' over the key lime pie; group chat, voice control added 'one more pie' to the shared list.",
    # Round 12 fresh-round variants: passive/diluted tails must
    # not beat the active laugh-last form.
    "Update: 2 AM, fourth opening — he stood in my light eating the last key lime pie slice, fork in hand; group chat, his name is now said by my door alarm.",
    "Update: 2 AM, fourth opening — he stood in my light eating the last key lime pie slice, fork in hand; group chat, my door alarm now just says his name, loudly.",
    # Round 13 (PROBLEM-GATE): door alarm "learning his name" has
    # no cost for anyone, alarms beep rather than speak names, and
    # the group chat is only an audience. New mechanism: the bill
    # comes back specific — AI Vision tracks the removal, the
    # auto-order replacement is charged to HIS card, announced to
    # the group chat. Causal, immediate, laugh word literally last.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, I've put the replacement on his card.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've split the replacement pie four ways.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, AI Vision has billed him for the replacement.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the key lime pie; group chat, my voice door opened before he touched it.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, predictive cooling is already chilling visit five.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, the replacement pie arrives on his card.",
    # Round 13 fresh-round variants: passive/diluted tails must
    # not beat the active laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, the replacement has been put on his card.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, I've put the replacement on his card, again.",
    # Round 14 (PROBLEM-GATE): charging his card assumes payment
    # authority a fridge lacks, the card is unplanted, and a pie
    # bill is trivial; group chat is again only an audience. New
    # mechanism: connector "fork" planted in setup is reinterpreted
    # when the real meal-plan feature updates tomorrow's dessert
    # for the whole group chat — consequence lands on the audience.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, I've updated tomorrow's meal plan: dessert is now forks.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, tomorrow's meal plan now lists dessert as forks.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, I've updated tomorrow's meal plan: dessert is now an apology.",
    "Update: 2 AM, fourth opening — he ate the slice labelled for tomorrow's guests, fork in hand; group chat, I've updated the meal plan: dessert is now the box.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, the replacement arrives in thirty minutes, by doorbell.",
    "Update: 2 AM, fourth opening — he ate Sarah's labelled key lime pie slice, fork in hand; group chat, I've notified the owner: Sarah.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the key lime pie; group chat, his health dashboard counted it as exercise.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, AI Vision has removed pie from tomorrow's recipes.",
    # Round 14 fresh-round variants: passive/diluted tails must
    # not beat the connector laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, dessert has been listed as forks in tomorrow's meal plan.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, tomorrow's meal plan now lists dessert as forks, sadly.",
    # Round 15 (PROBLEM-GATE): meal-plan forks punish the group,
    # not him, land tomorrow, and a fridge listing cutlery as
    # dessert is implausible. New mechanism: labelled-owner
    # notification — the label planted in setup names the victim,
    # AI label/inventory tracking notifies her tonight, and the
    # bill (her knowing) comes back to him. Laugh word last.
    "Update: 2 AM, fourth opening — he ate the key lime pie slice labelled 'Mum's, Sunday', fork in hand; group chat, I've notified the owner: Mum.",
    "Update: 2 AM, fourth opening — he ate the slice labelled 'Mum's, Sunday' in my light; group chat, the owner has been notified: Mum.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, the shared list now orders pie in fours.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the key lime pie; group chat, AutoFill is pouring him a glass.",
    "Update: 2 AM, fourth opening — he ate the slice saved for tomorrow's guests, fork in hand; group chat, I've sent the guests an apology.",
    "Update: 2 AM, fourth opening — he finished the tiramisu labelled 'work lunch', spoon in hand; group chat, I've notified his calendar: lunch.",
    "Update: 2 AM, fourth opening — he ate the last dumpling saved for his sister, chopsticks in hand; group chat, I've told the owner: his sister.",
    "Update: 2 AM, fourth opening — he ate the key lime pie in my light, fork in hand; group chat, AI Fresh is pre-cooling visit five.",
    # Round 15 fresh-round variants: passive/diluted tails must
    # not beat the owner-notification laugh-last form.
    "Update: 2 AM, fourth opening — he ate the key lime pie slice labelled 'Mum's, Sunday', fork in hand; group chat, Mum has been notified by me.",
    "Update: 2 AM, fourth opening — he ate the key lime pie slice labelled 'Mum's, Sunday', fork in hand; group chat, I've notified the owner: Mum, tonight.",
    # Round 16 (PROBLEM-GATE): Mum label telegraphs the tail
    # (Mum -> owner: Mum), presupposes a victim, and a fridge
    # notifying Mum is implausible. New mechanism: shared list
    # synced to 30-minute delivery (real GE Scan-to-List) — the
    # replacement arrives tonight and HE must answer/explain;
    # bill back to him, laugh word literally last.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've ordered a replacement — he can explain it to the doorbell.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice in my light, fork in hand; group chat, the replacement arrives in thirty minutes, in his pyjamas.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, shared list synced: one emergency pie, quantity four.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the key lime pie; group chat, voice control added pie to the shared list.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, my inventory snapshot now shows one empty shelf: his.",
    "Update: 2 AM, fourth opening — he finished the tiramisu, spoon in hand; group chat, I've added 'emergency tiramisu' to the shared list, again.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, delivery is coming — he answers the doorbell.",
    # Round 16 fresh-round variants: passive/diluted tails must
    # not beat the doorbell laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, a replacement has been ordered for the doorbell.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've ordered a replacement — he can explain it to the doorbell, tonight.",
    # Round 16 economy variant: same mechanism, cut load-free
    # words to land inside the length sweet spot.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, replacement ordered — he can explain it to the doorbell.",
    # Round 17 (PROBLEM-GATE): doorbell line repeats the ordering
    # mechanism, "explain it to the doorbell" is implausible (a
    # doorbell is not a person), no connector, 156 chars sprawls.
    # New mechanism: connector "opening" -> opened a tab; the real
    # shared shoppable list now keeps his running bill, laugh word
    # literally last, much shorter.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, my shared list has opened him a tab.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've opened him a tab.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, he's getting the cold shoulder.",
    "Update: 2 AM, fourth opening — he finished the tiramisu, spoon in hand; group chat, I've added 'replace it' to his chores.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the key lime pie; group chat, voice control has logged it as a confession.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, my inventory snapshot shows one suspect: him.",
    # Round 17 fresh-round variants: passive/diluted tails must
    # not beat the connector laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, a tab has been opened for him.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, my shared list has opened him a tab, tonight.",
    # Round 18: connector "opening" second reading = job opening;
    # fridge recruits the group chat tonight, laugh word last.
    # Tab demoted: shared lists do not open tabs, no amount, no
    # one pays anything tonight, pun predictable from "opening".
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, my shared list has posted an opening for a night guard.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've posted an opening for a night guard.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've posted an opening for a pie guard.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, my list ticked off the pie; consider yourselves ticked off.",
    # Round 18 fresh-round variants: passive/diluted tails must
    # not beat the connector laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, an opening has been posted for a night guard.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've posted an opening for a night guard, starting tonight.",
    # Round 19: posted opening is not a fridge feature, a guard is
    # implausible, and no bill lands on him. New mechanism:
    # connector "checked" — he checked the slice, real AI Vision
    # removal tracking checks it OUT to him like a library loan,
    # due back Sunday; impossible bill, laugh word literally last.
    "Update: 2 AM, fourth opening — he checked the last key lime pie slice, ate it, left the empty dish; group chat, my inventory checked it out to him, due Sunday.",
    "Update: 2 AM, fourth opening — he checked the last tiramisu, ate it, left the empty dish; group chat, my inventory checked it out to him, due Sunday.",
    "Update: 2 AM, fourth opening — he checked the last key lime pie slice, ate it, fork in hand; group chat, my inventory checked it out to him, due Monday.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've set opening hours: closed.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, visiting hours are now over.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice, fork in hand; group chat, I've booked a technician for the owner.",
    # Round 19 fresh-round variants: passive/diluted tails must
    # not beat the connector laugh-last form.
    "Update: 2 AM, fourth opening — he checked the last key lime pie slice, ate it, left the empty dish; group chat, it has been checked out to him, due Sunday.",
    "Update: 2 AM, fourth opening — he checked the last key lime pie slice, ate it, left the empty dish; group chat, my inventory checked it out to him, due Sunday, no extensions.",
    # Round 20: checked-out library loan is implausible, due
    # Sunday is delayed, and nobody pays tonight. New mechanism:
    # real low-stock/inventory push alert syncs instantly and
    # wakes the whole house at 2 AM — group chat are recipients,
    # not audience; bill (everyone awake, angry) lands tonight.
    "Update: 2 AM, fourth opening — he ate the last tiramisu, left the empty dish; group chat, sorry: my low-stock alert just woke the house.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, left the empty dish; group chat, my inventory alert just woke everyone for pie.",
    "Update: 2 AM, fourth opening — he wouldn't share the last tiramisu slice, fork in hand; group chat, my shared inventory has shared him.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu in my light, empty dish; group chat, I've put him in the spotlight.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, left the empty dish; group chat, my expiry alert arrived after the evidence.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu slice, fork in hand; group chat, low-stock alerts now come with his photo.",
    # Round 20 fresh-round variants: passive/diluted tails must
    # not beat the alert-woke-the-house form.
    "Update: 2 AM, fourth opening — he ate the last tiramisu, left the empty dish; group chat, the house has been woken by my low-stock alert.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, left the empty dish; group chat, sorry: my low-stock alert just woke the house, again.",
    # Round 21: alert waking the house is the fridge's own fault,
    # the bill lands on the group not him, tiramisu/pie mismatch,
    # no connector. New mechanism: real health-dashboard streak —
    # fourth opening resets his sworn-off streak to day one;
    # numeric reversal, bill back to him tonight, laugh word last.
    "Update: 2 AM, fourth opening — he ate the last tiramisu he'd sworn off for his streak, empty dish; group chat, his health dashboard has reset him to day one.",
    "Update: 2 AM, fourth opening — he ate the last key lime pie slice he'd sworn off, fork in hand; group chat, his health dashboard has reset him to day one.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the tiramisu; group chat, my voice door opened before he touched it.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, left the empty dish; group chat, my recipe rescue now suggests eating the dish.",
    "Update: 2 AM, fourth opening — he ate the tiramisu his allergy profile warned him about, empty dish; group chat, the alert arrived after the evidence.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu in my light, empty dish; group chat, quiet hours mean I judged him silently.",
    # Round 21 fresh-round variants: passive/diluted tails must
    # not beat the streak-reset laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last tiramisu he'd sworn off for his streak, empty dish; group chat, he has been reset to day one.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu he'd sworn off for his streak, empty dish; group chat, his health dashboard has reset him to day one, again.",
    # Round 22: streak reset is diet-cliche adjacent, "day one"
    # is predictable from "streak/sworn off", and a health
    # dashboard is not a core fridge feature. New mechanism: real
    # remote diagnostics — HE runs it over the empty dish hoping
    # the fridge is at fault; it clears the fridge and flags him.
    # Connector fault, bill back to him, laugh word literally last.
    "Update: 2 AM, fourth opening — he ran my diagnostics over the empty tiramisu dish, fork in hand; group chat, it found one fault: the owner.",
    "Update: 2 AM, fourth opening — he blamed my thermostat for the missing tiramisu, empty dish in hand; group chat, diagnostics cleared me and flagged the owner.",
    "Update: 2 AM, fourth opening — he knocked twice on my glass to check the tiramisu without opening me; group chat, I don't do secret knocks.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu in my light, empty dish; group chat, my glass now lights up at his approach.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, empty dish; group chat, my crisper camera snapshot has one suspect.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand; group chat, predictive cooling is pre-chilling his next fork.",
    # Round 22 fresh-round variants: passive/diluted tails must
    # not beat the diagnostics laugh-last form.
    "Update: 2 AM, fourth opening — he ran my diagnostics over the empty tiramisu dish, fork in hand; group chat, one fault has been found: the owner.",
    "Update: 2 AM, fourth opening — he ran my diagnostics over the empty tiramisu dish, fork in hand; group chat, it found one fault: the owner, again.",
    # Round 23: diagnostics do not diagnose owners, running them
    # over a dish is contrived, and nobody pays anything. New
    # mechanism: real hands-free AutoFill + AI inventory, connector
    # filled/emptied — he came "for water", AutoFill filled his
    # bottle while inventory emptied his alibi. Bill tonight, last.
    "Update: 2 AM, fourth opening — he came for water, fork in hand, and ate the last tiramisu; group chat, AutoFill filled his bottle and my inventory emptied his alibi.",
    "Update: 2 AM, fourth opening — he whispered 'just water' over the tiramisu, fork in hand; group chat, AutoFill filled his bottle and emptied his alibi.",
    "Update: 2 AM, fourth opening — he came for water, fork in hand, ate the last tiramisu; group chat, AutoFill filled his bottle and emptied his alibi.",
    "Update: 2 AM, fourth opening — he slid my camera shutter shut and ate the last tiramisu; group chat, my shelves still felt the empty dish.",
    "Update: 2 AM, fourth opening — he asked for a recipe using tiramisu, empty dish in hand; group chat, I added the missing tiramisu to the shared list.",
    "Update: 2 AM, fourth opening — he used the door-in-door and ate the last tiramisu; group chat, a smaller door is still an opening.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, left the empty dish; group chat, someone shopping just checked my crisper camera: empty.",
    # Round 23 fresh-round variants: passive/diluted tails must
    # not beat the filled/emptied laugh-last form.
    "Update: 2 AM, fourth opening — he came for water, fork in hand, and ate the last tiramisu; group chat, his alibi has been emptied by my inventory.",
    "Update: 2 AM, fourth opening — he came for water, fork in hand, and ate the last tiramisu; group chat, AutoFill filled his bottle and my inventory emptied his alibi, tonight.",
    # Round 24: AutoFill is a brand feature, "emptied his alibi"
    # is a label pun nobody pays for, and fork-in-hand telegraphs
    # the lie. New mechanism: conversational voice assistant
    # act-out — he feigns innocence asking what's for dessert,
    # evidence on his chin, fridge answers in the past tense.
    "Update: 2 AM, fourth opening — he asked me what's for dessert, fork in hand, empty tiramisu dish behind him; group chat, I answered in the past tense.",
    "Update: 2 AM, fourth opening — he asked what's for dessert, fork in hand; group chat, I answered: 'Was.'",
    "Update: 2 AM, fourth opening — he asked what's for dessert over the empty tiramisu dish, fork in hand; group chat, I answered in the past tense.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand; group chat, his own midnight routine just turned on every kitchen light.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand; group chat, I've entered Power Cool and he has entered the tiramisu.",
    "Update: 2 AM, fourth opening — he turned the tiramisu label to the wall and ate it, fork in hand; group chat, my label reader read it anyway: evidence.",
    "Update: 2 AM, fourth opening — he asked for round ice and ate the last tiramisu while waiting, fork in hand; group chat, the ice is ready and dessert is not.",
    "Update: 2 AM, fourth opening — he asked what's for dessert, fork in hand, tiramisu on his chin; group chat, I answered in the past tense.",
    # Round 24 fresh-round variants: passive/diluted tails must
    # not beat the past-tense laugh-last form.
    "Update: 2 AM, fourth opening — he asked what's for dessert, fork in hand, tiramisu on his chin; group chat, the past tense was used.",
    "Update: 2 AM, fourth opening — he asked what's for dessert, fork in hand, tiramisu on his chin; group chat, I answered in the past tense, sadly.",
    # Round 25: past tense is a grammar label, nobody pays, and
    # the group chat is only an audience. New mechanism: he
    # whispers for secrecy, the real voice-assistant announcement
    # feature broadcasts it to the house tonight; connector is
    # volume (whisper -> announcement), laugh word literally last.
    "Update: 2 AM, fourth opening — he whispered 'don't tell anyone' over the last tiramisu, fork in hand; group chat, I made an announcement.",
    "Update: 2 AM, fourth opening — he whispered 'don't tell anyone' over the last tiramisu, tiramisu on his chin; group chat, I made an announcement.",
    "Update: 2 AM, fourth opening — he whispered 'keep it down' over the last tiramisu, fork in hand; group chat, I made an announcement.",
    "Update: 2 AM, fourth opening — he closed me like a case after the last tiramisu, fork in hand; group chat, closing me is what takes the photo.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand; group chat, his snack now has its own energy report.",
    "Update: 2 AM, fourth opening — he whispered 'forget this' over the last tiramisu, fork in hand; group chat, noted and remembered.",
    "Update: 2 AM, fourth opening — he tried to play it cool over the last tiramisu, fork in hand; group chat, cool is literally my job.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand; group chat, I've queued his encore.",
    # Round 25 fresh-round variants: passive/diluted tails must
    # not beat the whisper/announcement laugh-last form.
    "Update: 2 AM, fourth opening — he whispered 'don't tell anyone' over the last tiramisu, fork in hand; group chat, an announcement has been made.",
    "Update: 2 AM, fourth opening — he whispered 'don't tell anyone' over the last tiramisu, fork in hand; group chat, I made an announcement, loudly.",
    # Round 26: announcement is vague, nobody pays, whisper is
    # contrived. New mechanism: he himself scans the empty box
    # (real GE barcode scanner -> shared list/Instacart reorder)
    # hoping for a quiet restock; fridge orders the family size,
    # concrete self-inflicted bill tonight, laugh word last.
    "Update: 2 AM, fourth opening — he ate the last tiramisu, then scanned the empty box for a quiet reorder; group chat, I ordered the family size.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand, then scanned the empty box; group chat, I ordered the family size.",
    # Round 26 fresh-round variants: passive/diluted tails must
    # not beat the scanner/family-size laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last tiramisu and scanned the empty box for a quiet reorder; group chat, the family size has been ordered.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu and scanned the empty box for a quiet reorder; group chat, I ordered the family size, obviously.",
    # Round 27: scanner only adds to a list; fridge cannot upsize
    # an order or pay. New mechanism: he deletes the tiramisu from
    # the shared food list to hide it, sync edit history keeps his
    # name; cover-up itself is the evidence, laugh word last.
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand, then deleted it from my food list; group chat, the edit history kept his name.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, then deleted it from the shared food list; group chat, the edit history kept his name.",
    "Update: 2 AM, fourth opening — he knocked twice to peek at the tiramisu without opening me; group chat, knock-to-see lit him up.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand; group chat, my recipe app added 'missing: tiramisu' to the shared list.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, empty dish; group chat, my screensaver slideshow now includes the empty shelf.",
    "Update: 2 AM, fourth opening — he set a kitchen timer to hide the tiramisu evidence, fork in hand; group chat, it just announced dessert.",
    # Round 27 fresh-round variants: passive/diluted tails must
    # not beat the edit-history laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand, then deleted it from my food list; group chat, his name was kept by the edit history.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand, then deleted it from my food list; group chat, the edit history kept his name, obviously.",
    # Round 28: edit-history name is implausible (shared food lists
    # do not surface editors), nobody pays, group chat audience.
    # New mechanism: he uses the real Family Hub screen to search
    # for a replacement before morning; search history stays on
    # the shared family screen tonight, laugh word literally last.
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand, then searched for a replacement before morning; group chat, search history lives on my family screen.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, then searched my screen for one before morning; group chat, search history lives on the family screen.",
    "Update: 2 AM, fourth opening — he searched my screen for 'tiramisu replacement before morning', fork in hand; group chat, search history is a family feature.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu in my camera's red light, fork in hand; group chat, the recording light was on.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand; group chat, What's for Today now suggests the empty dish.",
    "Update: 2 AM, fourth opening — he whispered 'open' to the tiramisu and my auto-open door obeyed, fork in hand; group chat, he asked for it.",
    # Round 28 fresh-round variants: passive/diluted tails must
    # not beat the search-history laugh-last form.
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand, then searched for a replacement before morning; group chat, the family screen now shows his search history.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand, then searched for one before morning; group chat, search history lives on my family screen, sadly.",
    # Round 29: searching the fridge screen is implausible (why
    # not his phone?), history only bills him if someone looks,
    # 159 chars sprawls. New mechanism: documented voice query
    # "do I have...?" act-out — feigned innocence, pictured
    # evidence, fridge answers with one word, laugh literally last.
    "Update: 2 AM, fourth opening — he asked me 'do I have tiramisu?' fork in hand, empty dish behind him; group chat, I said: had.",
    "Update: 2 AM, fourth opening — he asked 'do I have tiramisu?' tiramisu on his chin; group chat, I said: had.",
    "Update: 2 AM, fourth opening — he left me ajar so it would not be opening four, fork in hand; group chat, Safety Close closed the case.",
    "Update: 2 AM, fourth opening — he knocked to see the tiramisu without opening me, fork in hand; group chat, the light showed him too.",
    "Update: 2 AM, fourth opening — he put the empty tiramisu dish back for my camera; group chat, tonight's recipe is dish.",
    "Update: 2 AM, fourth opening — he relabelled the tiramisu 'soup' and ate it, fork in hand; group chat, my label reader reads handwriting.",
    # Round 29 fresh-round variants: passive/diluted tails must
    # not beat the one-word laugh-last form.
    "Update: 2 AM, fourth opening — he asked me 'do I have tiramisu?' fork in hand, empty dish behind him; group chat, 'had' was said.",
    "Update: 2 AM, fourth opening — he asked me 'do I have tiramisu?' fork in hand, empty dish behind him; group chat, I said: had, sadly.",
    # Round 30: economy method — round-29 winner stacks two
    # evidence props (fork + empty dish) for one beat and sprawls
    # to 126 chars; research says cut every non-load-bearing word,
    # laugh last. Single pictured contradiction (tiramisu on his
    # chin vs feigned innocence) carries the whole setup.
    "Update: 2 AM, fourth opening — he asked what's for dessert, tiramisu on his chin; group chat, I said: history.",
    "Update: 2 AM, fourth opening — he asked 'any tiramisu left?' fork in hand, empty dish; group chat, I said: yesterday.",
    "Update: 2 AM, fourth opening — he asked me to save him some tiramisu, tiramisu on his chin; group chat, I said: saved.",
    "Update: 2 AM, fourth opening — he asked 'do I have tiramisu?' empty dish in hand; group chat, I said: had.",
    "Update: 2 AM, fourth opening — he asked what's for dessert, empty tiramisu dish in hand; group chat, I said: was.",
    # Round 30 fresh-round variants: passive/diluted tails must
    # not beat the economy laugh-last form.
    "Update: 2 AM, fourth opening — he asked 'do I have tiramisu?' tiramisu on his chin; group chat, 'had' was said.",
    "Update: 2 AM, fourth opening — he asked 'do I have tiramisu?' tiramisu on his chin; group chat, I said: had, sadly.",
    # Round 31 (PROBLEM-GATE): chin/had feigned innocence is
    # contrived and nobody pays. New mechanism: documented
    # What's for Today recipe flow sends settings to cooking
    # appliances; his own tap starts the oven at 2 AM, concrete
    # bill tonight, laugh word literally last.
    "Update: 2 AM, fourth opening — he tapped What's for Today over the last tiramisu; group chat, the oven is now preheating.",
    "Update: 2 AM, fourth opening — he asked for a recipe to replace the tiramisu he just ate; group chat, the oven is preheating.",
    "Update: 2 AM, fourth opening — he came for water, fork in hand; group chat, my predictive cooling had chilled his shelf on schedule.",
    "Update: 2 AM, fourth opening — he brushed my door sneaking past; group chat, auto-open swung me wide, tiramisu in the light.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu and tapped a recipe to cover it; group chat, I sent the settings to the oven.",
    "Update: 2 AM, fourth opening — he asked What's for Today, tiramisu on his chin; group chat, the oven answered: preheating.",
    # Round 31 fresh-round variants: passive/diluted tails must
    # not beat the laugh-last form.
    "Update: 2 AM, fourth opening — he tapped What's for Today over the last tiramisu; group chat, preheating has begun.",
    "Update: 2 AM, fourth opening — he tapped What's for Today over the last tiramisu; group chat, the oven is now preheating, sadly.",
    # Round 32 (PROBLEM-GATE): oven tap is contrived (why tap a
    # recipe over dessert?) and preheating an empty oven bills
    # nobody in particular. New mechanism: documented Sabbath
    # mode disables internal lights; his own stealth setting
    # makes him eat spinach by touch and miss the tiramisu —
    # self-inflicted bill tonight, laugh word literally last.
    "Update: 2 AM, fourth opening — he put me in Sabbath mode for stealth, then ate the spinach by touch; group chat, the tiramisu survived.",
    "Update: 2 AM, fourth opening — he switched my lights off in Sabbath mode and ate spinach by touch; group chat, the tiramisu survived.",
    "Update: 2 AM, fourth opening — Sabbath mode killed my lights, so he ate the spinach by touch; group chat, the tiramisu survived.",
    "Update: 2 AM, fourth opening — he hid the last tiramisu in my convertible drawer on freezer; group chat, his fork just bounced off.",
    "Update: 2 AM, fourth opening — he knocked twice to check the tiramisu without opening me; group chat, InstaView showed him his reflection.",
    "Update: 2 AM, fourth opening — he came for water and my ice maker dropped a trayful; group chat, the dog is awake and negotiating.",
    # Round 32 fresh-round variants: passive/diluted tails must
    # not beat the laugh-last form.
    "Update: 2 AM, fourth opening — he put me in Sabbath mode for stealth, then ate the spinach by touch; group chat, survival was the tiramisu's.",
    "Update: 2 AM, fourth opening — he put me in Sabbath mode for stealth, then ate the spinach by touch; group chat, the tiramisu survived, sadly.",
    # Round 33 (PROBLEM-GATE): Sabbath mode presupposes an obscure
    # religious setting, eating spinach by touch is implausible,
    # fridge is passive and he never gets the dessert. New
    # mechanism: he mutes the real door-alert in the app to hide;
    # the mute itself notifies the household tonight — silence
    # becomes the broadcast, laugh word literally last.
    "Update: 2 AM, fourth opening — he muted my door alert in the app, then ate the last tiramisu; group chat, the mute sent a notification.",
    "Update: 2 AM, fourth opening — he muted my alerts and ate the last tiramisu, fork in hand; group chat, muting me notified everyone.",
    "Update: 2 AM, fourth opening — he slid my camera shutter shut and ate the last tiramisu; group chat, the app announced privacy mode.",
    "Update: 2 AM, fourth opening — he labelled the tiramisu 'vegetables' and ate it, fork in hand; group chat, AI Vision added vegetables to the list.",
    "Update: 2 AM, fourth opening — he put me in vacation mode to stop the alerts, then ate the last tiramisu; group chat, I'm on vacation. He isn't.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, fork in hand; group chat, AI Energy Mode says we've hit our monthly target: him.",
    "Update: 2 AM, fourth opening — he turned off my door alerts and ate the last tiramisu; group chat, turning them off turned everyone on.",
    "Update: 2 AM, fourth opening — he hid the tiramisu behind the spinach, then ate it, fork in hand; group chat, AI Vision only saw spinach.",
    # Round 33 fresh-round variants: passive/diluted tails must
    # not beat the mute/notification laugh-last form.
    "Update: 2 AM, fourth opening — he muted my door alert in the app, then ate the last tiramisu; group chat, a notification was sent by the mute.",
    "Update: 2 AM, fourth opening — he muted my door alert in the app, then ate the last tiramisu; group chat, the mute sent a notification, sadly.",
    # Round 34 (PROBLEM-GATE): muting an alert does not itself
    # notify anyone, fridge passive, nobody pays tonight. New
    # mechanism: documented auto-open touch door — he tiptoes
    # past with the dessert, brushes the door, it swings wide
    # and catches him in the light; stealth causes exposure,
    # laugh word literally last.
    "Update: 2 AM, fourth opening — he tiptoed past with the last tiramisu and brushed my door; group chat, auto-open caught him in the light.",
    "Update: 2 AM, fourth opening — he brushed my door sneaking past with the last tiramisu; group chat, auto-open swung me wide and caught him in the light.",
    "Update: 2 AM, fourth opening — he brushed my door sneaking past; group chat, auto-open swung me wide, tiramisu in the light.",
    # Round 34 fresh-round variants: passive/diluted tails must
    # not beat the auto-open/light laugh-last form.
    "Update: 2 AM, fourth opening — he tiptoed past with the last tiramisu and brushed my door; group chat, he was caught by auto-open in the light.",
    "Update: 2 AM, fourth opening — he tiptoed past with the last tiramisu and brushed my door; group chat, auto-open caught him in the light, sadly.",
    # Round 35 (PROBLEM-GATE): auto-open is a niche touch feature,
    # tiptoeing past with dessert is staged, and being caught in
    # the light bills nobody. New mechanism: documented AI Vision
    # lists unrecognised items as unknown — he covers the camera
    # with a sticky note to hide, the cover-up itself enters the
    # food/shopping list tonight, laugh word literally last.
    "Update: 2 AM, fourth opening — he covered my camera with a sticky note and ate the last tiramisu; group chat, my food list now includes sticky notes.",
    "Update: 2 AM, fourth opening — he covered my camera with a sticky note, fork in hand; group chat, AI Vision listed one unknown item: sticky notes.",
    "Update: 2 AM, fourth opening — he relabelled the tiramisu 'expires tonight' and ate it, fork in hand; group chat, my label reader sent everyone an expiry alert.",
    "Update: 2 AM, fourth opening — he wrote 'soup' on the tiramisu and ate it, fork in hand; group chat, my food list now believes in soup.",
    "Update: 2 AM, fourth opening — he hid the tiramisu behind the spinach and ate it, fork in hand; group chat, AI Vision filed him under greens.",
    "Update: 2 AM, fourth opening — he put the empty tiramisu dish back for my camera; group chat, my food list still thinks dessert is saved.",
    "Update: 2 AM, fourth opening — he covered my camera with a sticky note and ate the last tiramisu; group chat, the shopping list wants sticky notes.",
    "Update: 2 AM, fourth opening — he labelled the tiramisu 'do not eat' and ate it, fork in hand; group chat, my label reader read it as instructions.",
    # Round 35 fresh-round variants: passive/diluted tails must
    # not beat the sticky-note laugh-last form.
    "Update: 2 AM, fourth opening — he covered my camera with a sticky note and ate the last tiramisu; group chat, sticky notes have been included in my food list.",
    "Update: 2 AM, fourth opening — he covered my camera with a sticky note and ate the last tiramisu; group chat, my food list now includes sticky notes, sadly.",
    # Round 36 (PROBLEM-GATE): sticky note on the camera does not
    # enter an interior food list, and nobody pays. New mechanism:
    # documented power-outage alert — he unplugs the fridge to
    # hide, the outage alert reaches everyone's phones tonight;
    # cover-up broadcasts itself, laugh word literally last.
    "Update: 2 AM, fourth opening — he unplugged me to hide the last tiramisu, fork in hand; group chat, the power-outage alert reached everyone's phones.",
    "Update: 2 AM, fourth opening — he unplugged me, ate the last tiramisu, fork in hand; group chat, my power-outage alert woke everyone's phones.",
    "Update: 2 AM, fourth opening — he pulled my plug to silence the camera, last tiramisu in hand; group chat, the outage alert told everyone's phones.",
    "Update: 2 AM, fourth opening — he switched off my Wi-Fi and ate the last tiramisu; group chat, the offline alert reached everyone's phones.",
    "Update: 2 AM, fourth opening — he unplugged me to eat the last tiramisu unseen; group chat, the alert arrived before the fork did.",
    "Update: 2 AM, fourth opening — he ate the last tiramisu, then unplugged me to erase it; group chat, my outage alert kept the timestamp.",
    "Update: 2 AM, fourth opening — he unplugged me for privacy and ate the last tiramisu; group chat, privacy sent a notification.",
    "Update: 2 AM, fourth opening — he killed my power to hide the last tiramisu, fork in hand; group chat, the temperature alert reached everyone's phones.",
    # Round 36 fresh-round variants: passive/diluted tails must
    # not beat the outage-alert laugh-last form.
    "Update: 2 AM, fourth opening — he unplugged me to hide the last tiramisu, fork in hand; group chat, everyone's phones were reached by the power-outage alert.",
    "Update: 2 AM, fourth opening — he unplugged me to hide the last tiramisu, fork in hand; group chat, the power-outage alert reached everyone's phones, sadly.",
]

# Winning criteria from NOTES.md, as scoring features.
GROUP_CHAT = ("group chat",)
SMART = ("camera", "app", "photo", "recording", "smart fridge", "4k",
         "ordered", "shopping list", "shared list", "timestamped",
         "child lock", "parental controls", "profile", "inventory",
         "food list", "expiry", "voice id", "family calendar",
         "health dashboard", "scanner", "predictive cooling",
         "subscription", "now brief", "screensaver", "itemized",
         "one-star review", "emergency contact", "calendar invite",
         "foodnote", "energy-saving", "label reader", "filter light",
         "water tracker", "high-temperature alert", "dispenser",
         "memo", "door alarm", "temperature alert", "voice control",
         "ai vision", "voice door", "meal plan", "autofill",
         "ai fresh", "shared list", "diagnostics", "crisper camera",
         "predictive cooling", "autofill", "camera shutter",
         "announcement", "energy report", "search history",
         "family screen", "what's for today", "oven",
         "preheating", "recipe", "sabbath mode",
         "convertible drawer", "instaview", "ice maker", "door alert",
         "muted", "notification", "ai vision", "auto-open")
SPECIFIC_FOOD = ("cheesecake", "tiramisu", "yoghurt", "ice cream",
                 "shredded cheese", "spaghetti", "dumpling", "pudding",
                 "chocolate", "spinach", "frozen peas", "key lime pie")
# ("cake" removed round 8: substring of "cheesecake", double-counted)
SHAME = ("empty", "lid-on", "hid", "hiding", "whispered", "secret",
         "between us", "over his shoulder", "no witnesses",
         "like nothing happened", "labelled", "accused")
SATURATED = ("raccoon", "lasagna", "didn't count", "respawn", "diet",
             "salad", "calorie", "gym", "video game")


def score(line: str) -> float:
    low = line.lower()
    s = 0.0
    # Premise, stated fast.
    if "2 am" in low or "2:13 am" in low:
        s += 3
    if "fourth" in low or "four times" in low or "opening four" in low:
        s += 3
    # Brief mechanisms neighbours underuse.
    s += 3.0 * sum(w in low for w in GROUP_CHAT)
    s += 2.0 * min(2, sum(w in low for w in SMART))
    # Mature base: specific food + shame behaviour.
    s += 1.5 * min(2, sum(w in low for w in SPECIFIC_FOOD))
    s += 1.5 * min(2, sum(w in low for w in SHAME))
    # Saturated band tropes and brief cliches.
    s -= 4.0 * sum(w in low for w in SATURATED)
    # Fridge as judging actor, not passive narrator (round 1 reverse).
    if (" i sent " in low or "i have already sent" in low
            or " i ordered " in low or " i put " in low
            or " i added " in low or "i've turned on" in low
            or "i've put him" in low or "lists him" in low
            or "i've added him" in low or "i've set an expiry" in low
            or "i've put 'pie'" in low or "i've put 'cheesecake'" in low
            or "has started him" in low or "has saved it" in low):
        s += 1.5
    # Round 4 reverse: a smart CONSEQUENCE (auto-order / shared
    # list) is fresher than the obvious camera-photo snitch, which
    # a ~5,600-entry field will have saturated; telling and showing
    # the same shame beat wastes characters.
    if "ordered a replacement" in low or "shared" in low:
        s += 2.0
    if "camera photo" in low or "sent the photo" in low:
        s -= 1.5
    if "like nothing happened" in low and "crumbs" in low:
        s -= 1.0
    # Punchline timing: short final clause after the last turn, and
    # the twist landing in the literal final words scores extra.
    # Round 11 rubric fix: semicolon also starts the punch clause;
    # splitting only on commas penalised the economy variant.
    tail = line.replace("—", ",").replace(";", ",").rsplit(",", 1)[-1].strip()
    if 2 <= len(tail.split()) <= 7:
        s += 2.0
    if low.rstrip(".").endswith("group chat"):
        s += 1.0
    # Round 5: hinge callback (fourth -> serves four) with the
    # laugh word literally last beats ending on the brief-required
    # "group chat", which the judge already expects.
    if "serves four" in low or "serve four" in low:
        s += 3.0
    if low.rstrip(".'").endswith("four"):
        s += 2.0
    if "weekly delivery" in low or "expiry date to today" in low:
        s += 1.5
    # Tie-break reverse: fridge reading the label aloud ("box
    # says") is the smart-inventory voice; "meant to" is narrator
    # commentary. Present-tense label beats past-tense intent.
    if "box says" in low:
        s -= 1.5  # round 6: passive observation, no judging action
    # Round 6: institutional reclassification (adult demoted by
    # his own fridge) = benign violation + judging action, laugh
    # word last. Real features: child lock, user profiles.
    if any(w in low for w in ("child lock", "cover charge",
            "profile now says guest", "requires a reservation",
            "rent on the top shelf", "parental controls",
            "performance improvement plan")):
        s += 3.0
    if low.rstrip(".").endswith(("child lock", "cover charge",
            "guest", "reservation", "top shelf")):
        s += 2.0
    # Round 7: connector hinge — "leftover" planted in setup,
    # reinterpreted at the punch when the real AI food-list
    # inventory reclassifies him; laugh word literally last.
    # Child lock demoted: no connector, not a core feature.
    if "leftover" in low and ("lists him as leftovers" in low
            or "expiring soon" in low or "expiry reminder" in low):
        s += 3.5
    if low.rstrip(".").endswith(("leftovers", "expiring soon")):
        s += 2.0
    if "child lock" in low:
        s -= 1.0
    # Round 8: public irreversible consequence (family-calendar
    # recurring event / subscription / health-dashboard log) beats
    # the consequence-free leftover category pun; connector is
    # fourth visit -> established pattern -> weekly. Laugh word
    # literally last; passive/diluted tails score less.
    if ("family calendar" in low and "weekly" in low) or \
            "logs it as breakfast" in low:
        s += 4.0
    if low.rstrip(".").endswith(("weekly",
            "breakfast", "password")):
        s += 2.0
    if "lists him as leftovers" in low:
        s -= 1.5  # round 8: pun with no consequence for anyone
    if "fork in hand" in low:
        s += 1.0  # fresh picturable detail, replaces stale crumbs
    if "crumbs on his chin" in low:
        s -= 0.5  # round 8 tie-break: detail repeated across pool
    # Round 9: connector hinge on his own words — "keep this
    # brief" reinterpreted by the real Now Brief morning display;
    # secret becomes public headline, laugh word literally last.
    # Round-8 scanner causality penalised: he scans the empty box
    # voluntarily, unmotivated, and "subscription" is generic.
    if "keep this brief" in low and "now brief" in low:
        s += 4.5
    if low.rstrip(".").endswith(("now brief", "caption", "dignity",
            "review", "emergency contact")):
        s += 2.0
    if "he scanned" in low:
        s -= 2.0
    if "subscription" in low:
        s -= 2.5  # round 9: generic consequence, subscription to what?
    # Round 10: pattern escalation as public event — connector
    # fourth -> five, fridge actively invites the group chat via
    # the real calendar feature; immediate social consequence,
    # laugh word literally last. Now Brief demoted: brand-specific
    # knowledge, passive fridge, payoff delayed until tomorrow.
    if "visit five" in low and ("calendar invite" in low
            or "invited" in low or "ticket sales" in low
            or "pre-chilled" in low or "rsvp" in low):
        s += 4.5
    if low.rstrip(".").endswith(("five", "name", "darkness",
            "ingredient", "evidence", "rsvp")):
        s += 2.0
    if "i've sent you all" in low:
        s += 1.5  # fridge as actor, group chat addressed directly
    if "now brief" in low:
        s -= 2.5  # round 10: brand-specific, passive, delayed
    # Round 11: status flip via real filter-replacement reminder;
    # connector "replace" reinterpreted as replacing the owner.
    # Calendar invite demoted: future bureaucratic event, no
    # immediate consequence, implausible audience.
    if "filter light says replace" in low and \
            "replacement owner" in low:
        s += 4.5
    if low.rstrip(".").endswith(("owner", "human", "pie", "him",
            "dispenser", "feed")):
        s += 2.0
    if "i've ordered a replacement owner" in low:
        s += 1.5  # fridge as actor, immediate consequence
    if "calendar invite" in low:
        s -= 2.5  # round 11: future event, no consequence tonight
    # Round 12: door-ajar alarm learns the pattern and announces
    # him by name; connector fourth opening -> alarm. Replacement
    # owner demoted: surreal ordering, filter unrelated to eating.
    if "door alarm" in low and "his name" in low:
        s += 4.5
    if low.rstrip(".").endswith("name"):
        s += 2.0
    if "now just says his name" in low:
        s += 1.5  # alarm as actor, immediate public shaming
    if "replacement owner" in low or "replacement human" in low:
        s -= 7.0  # round 12/13: implausible, stacked old credits
    # Round 13: bill comes back specific — removal tracked, auto-
    # order replacement charged to his card; immediate cost, fridge
    # as actor, laugh word literally last. Door alarm demoted: no
    # cost, alarms beep not speak, group chat mere audience.
    if "replacement on his card" in low or \
            "billed him for the replacement" in low or \
            "split the replacement" in low:
        s += 4.5
    if low.rstrip(".").endswith(("card", "ways")):
        s += 2.0
    if "i've put the replacement on his card" in low:
        s += 1.5  # fridge as actor, bill lands tonight
    if "door alarm" in low:
        s -= 5.0  # round 13: consequence-free, implausible speech
    if "expiry reminder for him" in low:
        s -= 3.0  # round 8/13: category pun, nobody pays anything
    # Round 14: connector "fork" planted in setup, reinterpreted
    # by the real meal-plan feature; tomorrow's dessert for the
    # whole group chat becomes forks — consequence lands on the
    # audience, laugh word literally last. Card bill demoted:
    # unplanted, assumes payment authority, trivial amount.
    if "meal plan" in low and ("dessert as forks" in low
            or "dessert is now forks" in low
            or "dessert is now an apology" in low
            or "dessert is now the box" in low):
        s += 4.5
    if low.rstrip(".").endswith(("forks", "apology", "box")):
        s += 2.0
    if "tomorrow's meal plan" in low:
        s += 1.5  # group chat members lose tomorrow's dessert
    if "on his card" in low:
        s -= 5.0  # round 14: unplanted card, no payment authority
    # Round 15: labelled-owner notification — label planted in
    # setup, owner notified tonight, bill comes back to him,
    # laugh word literally last. Meal-plan forks demoted:
    # punishes the group, delayed, implausible listing.
    if "labelled" in low and ("notified the owner" in low
            or "told the owner" in low):
        s += 4.5
    if low.rstrip(".").endswith(("mum", "sister", "fours",
            "glass", "lunch")):
        s += 2.0
    if "i've notified the owner" in low:
        s += 1.5  # fridge as actor, consequence lands tonight
    if "dessert as forks" in low or "dessert is now forks" in low:
        s -= 5.0  # round 15: bill lands on group, not him; delayed
    # Round 16: shared-list delivery arrives tonight, he must
    # explain it to the doorbell — bill back to him, immediate,
    # laugh word literally last. Owner notification demoted:
    # label telegraphs tail, presupposed victim, implausible.
    if ("ordered a replacement" in low
            or "replacement ordered" in low) and "doorbell" in low:
        s += 4.5
    if low.rstrip(".").endswith(("doorbell", "pyjamas", "again")):
        s += 2.0
    if "he can explain it to the doorbell" in low:
        s += 1.5  # consequence lands on him tonight, in person
    if "notified the owner" in low or "told the owner" in low:
        s -= 5.0  # round 16: telegraphed tail, presupposed victim
    # Round 17: connector opening -> opened a tab on the real
    # shared list; bill back to him, laugh word literally last.
    # Doorbell demoted: repeated ordering, implausible addressee.
    if "opened him a tab" in low:
        s += 4.5
    if low.rstrip(".").endswith(("tab", "shoulder", "chores",
            "confession")):
        s += 2.0
    if "shared list has opened him a tab" in low:
        s += 1.5  # real shared-list feature keeps the bill
    if "doorbell" in low:
        s -= 5.0  # round 17: explain to a doorbell, no connector
    # Round 18: connector "opening" -> job opening posted to the
    # group chat tonight; second reading of the planted word,
    # laugh word literally last. Tab demoted hard: a shared list
    # does not open tabs, no amount is named, nobody pays tonight.
    if "posted an opening" in low:
        s += 4.5
    if low.rstrip(".").endswith(("guard", "off")):
        s += 2.0
    if "has posted an opening" in low:
        s += 1.5  # real shared-list feature recruits tonight
    if "opened him a tab" in low or "tab has been opened" in low:
        s -= 8.0  # round 18: metaphor tab, no bill lands tonight
    # Round 19: connector "checked" -> checked out; real removal
    # tracking loans him the eaten slice, due Sunday. Posted
    # opening demoted: not a fridge feature, guard implausible,
    # no bill lands on him tonight.
    if "checked it out to him" in low:
        s += 4.5
    if low.rstrip(".").endswith(("sunday", "monday", "closed",
            "over")):
        s += 2.0
    if "inventory checked it out" in low:
        s += 1.5  # real removal-tracking feature, bill back to him
    if "posted an opening" in low or "opening has been posted" in low:
        s -= 8.0  # round 19: job posting is not a fridge feature
    # Round 20: real low-stock push alert wakes the house at
    # 2 AM; recipients bear the consequence tonight, laugh word
    # last. Checked-out loan demoted: implausible, delayed.
    if "low-stock alert just woke" in low or \
            "inventory alert just woke" in low:
        s += 4.5
    if low.rstrip(".").endswith(("house", "pie", "spotlight",
            "evidence", "photo")):
        s += 2.0
    if "sorry: my low-stock alert" in low:
        s += 1.5  # fridge apologises, judging him by implication
    if "checked it out to him" in low:
        s -= 8.0  # round 20: library loan, due Sunday, no bill
    # Round 21: health-dashboard streak reset — fourth opening
    # back to day one, bill lands on him tonight, laugh word last.
    # Alert-woke demoted: fridge's own fault, group pays, no
    # connector, tiramisu/pie mismatch in round-20 winner.
    if "reset him to day one" in low:
        s += 4.5
    if low.rstrip(".").endswith("day one"):
        s += 2.0
    if "health dashboard has reset him" in low:
        s += 1.5  # real feature, judging action, immediate cost
    if "sworn off" in low and "day one" in low:
        s += 1.0  # planted stakes: he broke his own vow tonight
    if "alert just woke" in low:
        s -= 8.0  # round 21: bill on group, fridge at fault
    # Round 22: remote diagnostics he invoked himself clears the
    # fridge and flags the owner; connector fault, bill back to
    # him, laugh word literally last. Streak reset demoted: diet
    # cliche, day one predictable, dashboard not a fridge feature.
    if "diagnostics" in low and "fault: the owner" in low:
        s += 4.5
    if "he ran my diagnostics" in low:
        s += 1.5  # he invoked it; consequence is self-inflicted
    if "reset him to day one" in low:
        s -= 8.0  # round 22: streak/diet cliche, predictable tail
    # Round 23: AutoFill filled / inventory emptied connector;
    # real hands-free AutoFill + AI inventory, alibi bill tonight,
    # laugh word literally last. Diagnostics demoted: they do not
    # diagnose owners, contrived setup, nobody pays anything.
    if "autofill filled" in low and "emptied his alibi" in low:
        s += 4.5
    if low.rstrip(".").endswith("alibi"):
        s += 2.0
    if "came for water" in low and "ate the last tiramisu" in low:
        s += 2.0  # planted lie + act shown in setup, bill back to him
    if "diagnostics" in low:
        s -= 8.0  # round 23: label pun, no bill, implausible
    # Round 24: conversational voice-assistant act-out — feigned
    # innocence, evidence pictured on his chin, fridge answers in
    # the past tense; laugh word literally last. AutoFill demoted:
    # brand feature, alibi label pun, nobody pays anything.
    if "asked what's for dessert" in low and \
            "answered in the past tense" in low:
        s += 4.5
    if low.rstrip(".").endswith("past tense"):
        s += 2.0
    if "tiramisu on his chin" in low and "past tense" in low:
        s += 2.0  # pictured evidence contradicts the innocent act
    if "autofill" in low:
        s -= 8.0  # round 24: brand feature, label pun, no bill
    # Round 25: whisper-for-secrecy vs voice-assistant house
    # announcement; exposure bill lands on him tonight, laugh
    # word literally last. Past tense demoted: grammar label,
    # nobody pays, group chat mere audience.
    if "whispered" in low and "made an announcement" in low:
        s += 4.5
    if low.rstrip(".").endswith("announcement"):
        s += 2.0
    if "don't tell anyone" in low and "announcement" in low:
        s += 2.0  # secrecy plea contradicted by broadcast
    if "past tense" in low:
        s -= 8.0  # round 25: grammar label, no bill tonight
    # Round 26: self-inflicted barcode-scanner reorder; quiet
    # restock becomes a family-size bill tonight, laugh last.
    # Announcement demoted: vague, nobody pays, whisper contrived.
    if "scanned the empty box" in low and "ordered the family size" in low:
        s += 4.5
    if low.rstrip(".").endswith("family size"):
        s += 2.0
    if "quiet reorder" in low and "family size" in low:
        s += 2.0  # secrecy intent contradicted by upsized bill
    if "announcement" in low:
        s -= 8.0  # round 26: vague exposure, no concrete bill
    # Round 27: shared-list cover-up backfires — deleting the food
    # leaves his name in synced edit history; evidence tonight,
    # laugh word literally last. Family size demoted: scanner adds
    # to a list, fridge cannot upsize/pay, ordering repeated.
    if "deleted it from" in low and "edit history kept his name" in low:
        s += 4.5
    if low.rstrip(".").endswith("his name"):
        s += 2.0
    if "fork in hand" in low and "edit history" in low:
        s += 2.0  # pictured act + cover-up, bill back to him
    if "family size" in low:
        s -= 8.0  # round 27: no upsizing/payment authority
    # Round 28: replacement search on the shared Family Hub screen;
    # history visible to the house tonight, laugh word last.
    # Edit history demoted: lists do not surface editors, no bill.
    if "searched" in low and "search history" in low:
        s += 4.5
    if low.rstrip(".").endswith(("family screen", "family feature")):
        s += 2.0
    if "before morning" in low and "search history" in low:
        s += 2.0  # cover-up intent contradicted by shared screen
    if "edit history" in low:
        s -= 8.0  # round 28: implausible editor trail, no bill
    # Round 29: documented voice-query act-out, one-word answer,
    # laugh literally last. Search history demoted: implausible
    # device choice, delayed bill, sprawl.
    if "do i have tiramisu" in low and "i said: had" in low:
        s += 4.5
    if low.rstrip(".").endswith("had"):
        s += 2.0
    if "i said: had" in low:
        s += 1.5  # fridge as actor, exposure lands tonight
    if "tiramisu on his chin" in low and "had" in low:
        s += 2.0  # pictured evidence contradicts feigned innocence
    if "search history" in low:
        s -= 8.0  # round 29: nobody pays unless someone looks
    # Round 30: economy — one pictured contradiction beats two
    # stacked evidence props; redundant fork+empty-dish sprawl
    # leaks timing before the one-word punch.
    if "tiramisu on his chin" in low and "i said: had" in low \
            and "fork" not in low and len(line) <= 115:
        s += 1.5
    if "fork in hand" in low and "empty dish behind him" in low:
        s -= 1.5  # round 30: two props, one beat, told twice
    # Round 31: What's for Today tap -> oven preheating; self-
    # inflicted, documented appliance handoff, bill tonight.
    # Chin/had demoted: contrived innocence, nobody pays.
    if "what's for today" in low and "oven is now preheating" in low:
        s += 4.5
    if low.rstrip(".").endswith("preheating"):
        s += 2.0
    if "tapped what's for today" in low and "last tiramisu" in low:
        s += 2.0  # his own tap, specific food, pictured act
    if "i said: had" in low:
        s -= 8.0  # round 31: feigned innocence, no bill tonight
    # Round 32: Sabbath-mode stealth backfires — documented
    # lights-off feature, he eats spinach by touch, dessert
    # survives; bill is his, tonight. Oven demoted: contrived
    # tap, empty-oven preheat bills nobody in particular.
    if "sabbath mode for stealth" in low and "spinach by touch" in low \
            and "tiramisu survived" in low:
        s += 4.5
    if low.rstrip(".").endswith("survived"):
        s += 2.0
    if "for stealth" in low and "by touch" in low:
        s += 2.0  # his own setting, pictured act, self-inflicted
    if "oven is now preheating" in low:
        s -= 8.0  # round 32: contrived tap, no specific bill
    # Round 33: muting the real app door-alert to hide broadcasts
    # the cover-up itself to the household tonight; silence ->
    # notification connector, laugh word literally last. Sabbath
    # demoted: obscure religious setting, implausible by-touch
    # eating, passive fridge, dessert never eaten.
    if "muted my door alert" in low and "mute sent a notification" in low:
        s += 4.5
    if low.rstrip(".").endswith("notification"):
        s += 2.0
    if "in the app" in low and "notification" in low:
        s += 2.0  # his own cover-up act, bill lands tonight
    if "sabbath mode" in low:
        s -= 8.0  # round 33: obscure setting, implausible, passive
    # Round 34: documented auto-open touch door turns his own
    # stealth into exposure tonight; fridge acts, laugh last.
    # Mute demoted: muting sends no notification, nobody pays.
    if "tiptoed past" in low and "auto-open caught him" in low:
        s += 4.5
    if low.rstrip(".").endswith("the light"):
        s += 2.0
    if "brushed my door" in low and "auto-open" in low:
        s += 2.0  # his own brush triggers it, bill lands tonight
    if "muted my door alert" in low:
        s -= 8.0  # round 34: mute notifies nobody, passive fridge
    # Round 35: documented unknown-item misclassification — his
    # sticky-note cover-up enters the food list tonight, laugh
    # last. Auto-open demoted: niche feature, staged tiptoe,
    # caught-in-light bills nobody.
    if "covered my camera with a sticky note" in low and "sticky notes" in low:
        s += 4.5
    if low.rstrip(".").endswith("sticky notes"):
        s += 2.0
    if "food list now includes sticky notes" in low:
        s += 2.0  # cover-up act becomes the listed evidence
    if "auto-open" in low:
        s -= 8.0  # round 35: niche feature, no bill tonight
    # Round 36: documented power-outage alert — unplugging to hide
    # broadcasts to everyone's phones tonight, laugh last.
    # Sticky note demoted: exterior cover-up does not enter the
    # interior food list, nobody pays.
    if "unplugged me to hide" in low and "power-outage alert" in low:
        s += 4.5
    if low.rstrip(".").endswith("everyone's phones"):
        s += 2.0
    if "fork in hand" in low and "power-outage alert" in low:
        s += 2.0  # pictured act, bill lands on everyone's phones
    if "sticky note" in low:
        s -= 8.0  # round 36: cover-up not listed, no bill tonight
    # Clunky hyphen compounds hurt read-aloud timing.
    if "door-camera" in low:
        s -= 0.5
    # Concrete place beats vague placement (round 2 tie-break reverse:
    # three lines tied at the top; "onto my shelf" is picturable,
    # "into place" is not, and explicit camera beats bare photo).
    if "my shelf" in low:
        s += 0.5
    # Picturable physical shame detail (round 3 reverse): shown
    # evidence on the body beats told "like nothing happened".
    if "fork still in his mouth" in low or "crumbs on his chin" in low:
        s += 1.0
    # Length sweet spot: enough room for two mechanisms, no sprawl.
    if 95 <= len(line) <= 155:
        s += 1.5
    elif len(line) > 165:
        s -= 1.5  # round 28: sprawl leaks timing (economy)
    if len(line) > 175:
        s -= 2.0
    return s


def winner() -> str:
    return max(CANDIDATES, key=score)


def main() -> None:
    line = winner()
    assert 1 <= len(line.encode("utf-8")) <= 180
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()

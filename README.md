[![make.fun](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/Joppy26/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/Joppy26/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

# What the Fridge Grumbles at 2 AM

Bounty: https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5

> Two a.m. again: you stare into my light like answers live here, between three-week rice and a sauce that expired in October. Close me.

## Approach

Candidates considered:

- "I hum all night keeping your milk alive, and at 2 AM you open me just to sigh at leftovers you swore you'd eat Tuesday." Warm, but the hum and the sigh soften the cold voice.
- "Close the door. The light's not a confession booth, and that potato salad has been legally dead since Thursday." A good opener, but the confession booth is a borrowed joke and the fridge disappears behind it.
- "You bought kale for a new life, then left it to rot behind cake. I keep the evidence cold; that's my whole job." Specific and deadpan, but it never lands in the 2 AM doorway moment.
- "At 2 AM you want a snack, not answers, so stop interrogating the cheese and take the leftovers you keep lying about." Close, though "interrogating the cheese" is sillier than the fridge's actual grievance: being stared into, lit, and left holding expired things.

The strongest draft was: "Two a.m. again: you stare into my light like answers live here, next to three-week rice and a sauce that died in October." It has the scene (door open in the dark, the stare, the light), the stock-taking (forgotten rice, long-dead sauce), and a flat cold register. One revision sharpened it: "next to" became "between", which puts the imaginary answers physically wedged among the leftovers, "died in October" became "expired in October" for the more bureaucratic, label-reading voice of an appliance forced to keep things past their date, and a two-word final turn was added, "Close me.", so the complaint ends with the fridge's only real demand instead of trailing off on the inventory. The final line is 134 characters, 135 with the trailing newline, inside the 139-character limit for entry.txt.

## Run

```sh
python3 main.py
```

Writes the line plus a trailing newline, UTF-8, to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints it. Standard library only, deterministic.

## License

MIT. See [LICENSE](LICENSE).

# makefun-hamster-croissant-rescue

[![make.fun · u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/yangguang155/makefun-hamster-croissant-rescue/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/yangguang155/makefun-hamster-croissant-rescue/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

The rescue is going badly. A giant croissant tips steeply off the
edge of a cozy kitchen counter, flakes showering down, while a tiny
hamster in a string harness — anchored to a heavy blue mug — leans
back with eyes squeezed shut, hauling on the rope tied around the
croissant. Below the counter, a big golden dog waits with its mouth
wide open, directly under the croissant's tip. Wordless — no text,
letters, captions or sound-effect lettering anywhere in the image.

## Run

```bash
python3 main.py
```

Writes the picture to `/output/entry.png` (1024x1024 PNG, under
1 MiB). Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Bounty: "Hamster vs. Croissant: The Wordless Rescue"
  ($2.02, 5 places, free entry, ends 2026-12-27 09:03 UTC).
- Judge criteria, in order: (1) the scene itself, (2) wordless
  comic read, (3) visual storytelling, (4) charm/craft,
  (5) freshness.
- Built for thumbnail readability — three beats that survive at
  160px: the giant croissant tipping off the counter edge with
  falling flakes (the peril), the tiny harness hamster hauling the
  rope against its mug anchor (the rescue), and the big dog's open
  mouth waiting below (the stakes).
- Revision (2026-12-27, editor pass): entrypoint rewritten with
  pathlib plus an explicit PNG validation step and re-run locally;
  output verified byte-identical to entry.png. The picture and its
  wordless three-beat composition are unchanged.
- Revision 2 (2026-12-27): validation comment added after a second
  local run confirmed the same byte-identical output; no change to
  the image, the copy step, or the size/dimension gates.

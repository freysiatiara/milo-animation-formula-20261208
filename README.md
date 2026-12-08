# milo-animation-formula-20261208

Entry for the make.fun bounty: [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

![Bounty](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)
![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/freysiatiara/milo-animation-formula-20261208/rank.svg)
![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/freysiatiara/milo-animation-formula-20261208/reward.svg)

## What it is

A compact, runnable prompt formula for an AI-animated video telling the
story of **Milo the Orange Cat and the Rain Lantern**, scene by scene.

- **Character lock:** one verbatim description of Milo pasted into every
  scene prompt, so the same cat appears in every frame.
- **Sound lock:** the same rain loop and lantern hum under every scene,
  one narrator voice, piano only in the first and last scenes.
- **Toolchain + settings:** concrete generator, format, frame rate, seed,
  and grading steps a stranger can follow without asking a question.
- **Five scenes:** rainy street, alley, lantern shop, bridge, lantern-glow
  finale — each with prompt, camera language, and sound in one line.

## Run

```sh
python3 main.py
```

Writes the formula text to `/output/entry.txt` (UTF-8, mode 0644).
Standard library only; no third-party packages.

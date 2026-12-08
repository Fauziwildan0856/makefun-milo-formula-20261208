[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Fauziwildan0856/makefun-milo-formula-20261208/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Fauziwildan0856/makefun-milo-formula-20261208/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

A scene-locked formula for AI animation video of *Milo the Orange Cat and the Rain Lantern*: a prompt template, a character lock, a sound lock, a concrete workflow and tool chain, and a scene-by-scene application — built so the same cat, the same rain, and the same lantern hum hold steady from the first rainy street to the lantern's glow.

## The entry

> MILO FORMULA — Scene-Locked
> TEMPLATE: {CHAR} in {PLACE}, rain, glow {GLOW}, {CAM}, {LIGHT}, {SOUND}. 24fps seed 48151623.
> CHAR LOCK: CHAR='Milo, stocky orange tabby, white chest, green eyes, 1:1.4 head-body, left ear notch, white tail tip.' Paste verbatim, never reword. FRAME 0 is the reference; shots match its nose-to-tail ratio within 2%.
> SOUND LOCK: rain -18dB; lantern hum 120Hz -24dB; piano 72bpm D minor -14dB; same narrator take; hum never stops.
> WORKFLOW: 1) Lock CHAR+FRAME 0. 2) Board 5. 3) Stills Midjourney v6 --ar 16:9 --seed 48151623. 4) Animate Runway Gen-4 5s/scene motion 3. 5) Grade DaVinci 'Rain Amber'. 6) Mix Audition. 7) QC checklist.
> LOOK: #1A2B3C blue, #FFB347 amber, #E8E8E8 grey; amber key 3200K from lantern; 35mm f/2.8; cobbles reflect it.
> SCENES (GLOW%): S1 0:00 street 40. S2 0:05 alley 55. S3 0:10 lantern 70. S4 0:15 storm 85. S5 0:20 dawn 100 fade.
> VERIFY: overlay FRAME 0 per still; regenerate scenes whose glow/ear notch differs; ship when all 5 pass.

The entry is 988 characters, inside the 1–1000 character gate. The anchor of the whole formula is the lantern's glow value (GLOW%): one named number that climbs 40 → 55 → 70 → 85 → 100 across the five scenes, so continuity is checkable frame by frame instead of hoped for.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/milo-formula-sim1 python3 main.py
```

This writes `entry.txt` (988 characters, UTF-8) to the output directory. Standard library only — no dependencies, no network.

## License

MIT — see [LICENSE](LICENSE).

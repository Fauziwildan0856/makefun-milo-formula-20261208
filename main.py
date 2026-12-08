"""Scene-Locked: The Milo Animation Formula.

Writes the formula entry (a prompt template, character lock, sound lock,
workflow/tool chain and scene-by-scene application for Milo the Orange Cat
and the Rain Lantern) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only.
"""

import os

ENTRY = """MILO FORMULA \u2014 Scene-Locked
TEMPLATE: {CHAR} in {PLACE}, rain, glow {GLOW}, {CAM}, {LIGHT}, {SOUND}. 24fps seed 48151623.
CHAR LOCK: CHAR='Milo, stocky orange tabby, white chest, green eyes, 1:1.4 head-body, left ear notch, white tail tip.' Paste verbatim, never reword. FRAME 0 is the reference; shots match its nose-to-tail ratio within 2%.
SOUND LOCK: rain -18dB; lantern hum 120Hz -24dB; piano 72bpm D minor -14dB; same narrator take; hum never stops.
WORKFLOW: 1) Lock CHAR+FRAME 0. 2) Board 5. 3) Stills Midjourney v6 --ar 16:9 --seed 48151623. 4) Animate Runway Gen-4 5s/scene motion 3. 5) Grade DaVinci 'Rain Amber'. 6) Mix Audition. 7) QC checklist.
LOOK: #1A2B3C blue, #FFB347 amber, #E8E8E8 grey; amber key 3200K from lantern; 35mm f/2.8; cobbles reflect it.
SCENES (GLOW%): S1 0:00 street 40. S2 0:05 alley 55. S3 0:10 lantern 70. S4 0:15 storm 85. S5 0:20 dawn 100 fade.
VERIFY: overlay FRAME 0 per still; regenerate scenes whose glow/ear notch differs; ship when all 5 pass."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

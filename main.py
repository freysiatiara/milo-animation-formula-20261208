"""Milo Animation Formula -- entry writer.

Writes the scene-locked animation formula for "Milo the Orange Cat
and the Rain Lantern" to /output/entry.txt (UTF-8, mode 0644).
Standard library only.
"""

import os

ENTRY = """CHARACTER LOCK (paste verbatim into every scene): Milo, a small orange tabby cat with big amber eyes, cream belly, tiny brass bell collar.
S1 Rainy street: Milo shakes off rain under a flickering streetlamp; wide, slow dolly-in; rain, soft piano.
S2 Alley: Milo follows a glowing paper lantern down a wet alley; low tracking shot; rain, hum.
S3 Lantern shop: Milo noses a wall of warm lanterns; close-up, amber eyes; bell, hum.
S4 Bridge: Milo carries the lantern over a wooden bridge; crane shot; rain, rising strings.
S5 Finale: Milo lifts the lantern, rain stops, warm glow fills the street; slow pull-back; hum swells, piano resolves.
TOOLCHAIN: Runway Gen-4 or Kling 2.1, 16:9, 24fps, 5s/scene, seed 42 locked, image-to-video from one Milo reference, motion brush on Milo and lantern only, denoise 0.35, CFG 7. Grade S1 first, lock it as LUT for S2-S5.
SOUND LOCK: same rain loop + lantern hum (60Hz, -18dB) in every scene; one warm, slow narrator; piano only in S1 and S5."""


def main():
    text = ENTRY
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry length out of bounds: %d chars" % len(text))
    if not text.strip():
        raise ValueError("entry is blank")
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry does not match expected content")


if __name__ == "__main__":
    main()

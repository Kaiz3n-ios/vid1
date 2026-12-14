#!/usr/bin/env python3
"""Create the quiet, original 160 BPM score used by the Code Desk film.

No third-party Python packages or external samples are required.
"""
from __future__ import annotations

import argparse
import math
import random
import wave
from array import array
from pathlib import Path

SAMPLE_RATE = 48_000
BEAT = 60 / 160


def hz(midi_note: int) -> float:
    return 440.0 * (2.0 ** ((midi_note - 69) / 12.0))


def pan_gains(pan: float) -> tuple[float, float]:
    angle = (max(-1.0, min(1.0, pan)) + 1.0) * math.pi / 4.0
    return math.cos(angle), math.sin(angle)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("/tmp/film-score.wav"))
    parser.add_argument("--duration", type=float, default=40.0)
    args = parser.parse_args()

    sample_count = round(args.duration * SAMPLE_RATE)
    mix = array("f", [0.0]) * (sample_count * 2)
    rng = random.Random(160)

    def add_tone(
        start: float,
        duration: float,
        midi_note: int,
        amplitude: float,
        pan: float,
        kind: str,
    ) -> None:
        first = max(0, round(start * SAMPLE_RATE))
        count = min(round(duration * SAMPLE_RATE), sample_count - first)
        if count <= 0:
            return
        left_gain, right_gain = pan_gains(pan)
        base = hz(midi_note)
        for index in range(count):
            t = index / SAMPLE_RATE
            if kind == "pad":
                attack = min(1.0, t / 0.42)
                release = min(1.0, (duration - t) / 0.55)
                envelope = max(0.0, attack * release)
                tone = (
                    math.sin(2.0 * math.pi * base * t)
                    + 0.22 * math.sin(2.0 * math.pi * base * 2.0 * t + 0.04)
                    + 0.07 * math.sin(2.0 * math.pi * base * 3.0 * t + 0.1)
                )
            elif kind == "kick":
                envelope = math.exp(-t * 13.0) * min(1.0, t / 0.008)
                falling = base + 34.0 * math.exp(-t * 22.0)
                tone = math.sin(2.0 * math.pi * falling * t)
            else:  # soft, bright mallet-like pluck
                envelope = math.exp(-t * 15.5) * min(1.0, t / 0.006)
                tone = (
                    math.sin(2.0 * math.pi * base * t)
                    + 0.16 * math.sin(2.0 * math.pi * base * 2.0 * t + 0.1)
                    + 0.035 * math.sin(2.0 * math.pi * base * 3.0 * t + 0.2)
                )
            value = amplitude * envelope * tone
            offset = (first + index) * 2
            mix[offset] += value * left_gain
            mix[offset + 1] += value * right_gain

    # A warm four-chord bed, with a soft attack and a long release at each change.
    chord_progression = [
        (50, 57, 62, 65),  # D minor
        (46, 53, 58, 62),  # B-flat major
        (41, 48, 53, 57),  # F major
        (48, 55, 60, 64),  # C major
    ]
    chord_seconds = 4.2
    for chord_index, start in enumerate(
        [i * chord_seconds for i in range(math.ceil(args.duration / chord_seconds))]
    ):
        chord = chord_progression[chord_index % len(chord_progression)]
        duration = min(chord_seconds + 0.12, args.duration - start)
        for voice, note in enumerate(chord):
            add_tone(
                start,
                duration,
                note,
                amplitude=0.0105 if voice < 3 else 0.0075,
                pan=(-0.42, -0.12, 0.16, 0.46)[voice],
                kind="pad",
            )

    # A round, understated downbeat every four beats.
    roots = (38, 34, 29, 36)  # D2, B-flat1, F1, C2
    bar = BEAT * 4
    for beat_index in range(math.ceil(args.duration / bar)):
        chord_index = int((beat_index * bar) / chord_seconds) % len(roots)
        add_tone(
            beat_index * bar,
            0.42,
            roots[chord_index],
            amplitude=0.048,
            pan=0.0,
            kind="kick",
        )

    # A restrained, alternating high-note motif at 160 BPM.
    motif = (74, 69, 72, 77, 79, 72, 69, 76, 74, 69, 72, 77, 81, 76, 72, 69)
    for beat_index in range(math.ceil(args.duration / BEAT)):
        note = motif[beat_index % len(motif)]
        add_tone(
            beat_index * BEAT,
            0.24,
            note,
            amplitude=0.018,
            pan=(-0.22 if beat_index % 2 == 0 else 0.22),
            kind="pluck",
        )

    # Tiny, soft paper/keyboard ticks at the scene cuts: tactile but never sharp.
    for hit_index, start in enumerate((0.0, 3.2, 8.0, 11.2, 27.2, 34.4, 37.6)):
        first = round(start * SAMPLE_RATE)
        count = min(round(0.028 * SAMPLE_RATE), sample_count - first)
        gain = 0.012
        for index in range(max(0, count)):
            t = index / SAMPLE_RATE
            noise = rng.uniform(-1.0, 1.0)
            value = gain * noise * math.exp(-t * 190.0)
            pan = -0.25 if hit_index % 2 == 0 else 0.25
            left_gain, right_gain = pan_gains(pan)
            offset = (first + index) * 2
            mix[offset] += value * left_gain
            mix[offset + 1] += value * right_gain

    peak = max(abs(value) for value in mix) or 1.0
    gain = 0.82 / peak
    pcm = array("h", (round(max(-1.0, min(1.0, value * gain)) * 32767) for value in mix))
    if pcm.itemsize != 2:
        raise RuntimeError("This Python build does not provide 16-bit array elements")
    if __import__("sys").byteorder != "little":
        pcm.byteswap()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(args.output), "wb") as output:
        output.setnchannels(2)
        output.setsampwidth(2)
        output.setframerate(SAMPLE_RATE)
        output.writeframes(pcm.tobytes())
    print(f"Wrote {args.output} ({args.duration:g}s, peak {peak * gain:.3f})")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Find the beats in a song so every cut and UI move can land on one.

Usage:
  python3 tools/beats.py <song.mp3> [--from 12.5] [--to 42.5] [--out beats.json]

Writes beats.json next to the song (or --out):
  bpm        the tempo
  beats      every beat, in seconds from the start of the song (or of --from)
  downbeats  the first beat of each bar (every 4th beat, the strongest phase)
  hits       the 12 hardest hits (kicks and snares), good for the big moments

Only needs ffmpeg and Python's standard library. Times are snapped to the real
hit nearest each beat, so a cut placed on beats[n] lands on the sound, not on a
grid that drifts.
"""
import argparse
import json
import math
import os
import struct
import subprocess
import sys

RATE = 11025   # samples a second, plenty for drums
HOP = 110      # about 100 frames a second (9.98 ms each)
FPS = RATE / HOP


def decode(path, start, end, lowpass=None):
    cmd = ['ffmpeg', '-v', 'error']
    if start:
        cmd += ['-ss', str(start)]
    if end:
        cmd += ['-to', str(end)] if not start else ['-t', str(end - start)]
    cmd += ['-i', path, '-ac', '1', '-ar', str(RATE)]
    if lowpass:
        cmd += ['-af', f'lowpass=f={lowpass}']
    cmd += ['-f', 's16le', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return struct.unpack(f'<{len(raw) // 2}h', raw)


def envelope(samples):
    """Loudness of each ~10 ms frame, then how much it jumped (onset strength)."""
    energy = []
    for i in range(0, len(samples) - HOP, HOP):
        frame = samples[i:i + HOP]
        energy.append(math.log1p(sum(s * s for s in frame) / HOP))
    onset = [0.0] + [max(0.0, energy[i] - energy[i - 1]) for i in range(1, len(energy))]
    mean = sum(onset) / max(1, len(onset))
    return [max(0.0, o - mean) for o in onset]


def tempo(onset, lo=70, hi=180):
    """Pick the beat length (in frames) whose echo in the onset curve is strongest."""
    best, best_lag = -1.0, None
    for bpm10 in range(lo * 10, hi * 10 + 1, 5):
        lag = FPS * 60 / (bpm10 / 10)
        l0 = int(lag)
        frac = lag - l0
        score = 0.0
        for i in range(len(onset) - l0 - 1):
            score += onset[i] * (onset[i + l0] * (1 - frac) + onset[i + l0 + 1] * frac)
        score /= max(1, len(onset) - l0)
        # songs are usually felt between 90 and 140, so lean that way a little
        score *= 1.0 + 0.15 * math.exp(-((bpm10 / 10 - 115) / 30) ** 2)
        if score > best:
            best, best_lag = score, lag
    return best_lag


def grid(onset, lag, sharp):
    """Find where the beat starts, then walk the grid and snap to the real hits in `sharp`."""
    n = len(onset)
    best, phase = -1.0, 0.0
    steps = 40
    for k in range(steps):
        p = lag * k / steps
        s, t = 0.0, p
        while t < n:
            s += onset[int(t)]
            t += lag
        if s > best:
            best, phase = s, p
    beats, t = [], phase
    win = max(1, int(0.07 * FPS))  # snap within 70 ms
    while t < n:
        c = int(round(t))
        lo, hi = max(0, c - win), min(n, c + win + 1)
        peak = max(range(lo, hi), key=lambda i: sharp[i]) if hi > lo else c
        beats.append(peak if sharp[peak] > 0 else c)
        t += lag
    return beats


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('song')
    ap.add_argument('--from', dest='start', type=float, default=0.0)
    ap.add_argument('--to', dest='end', type=float, default=None)
    ap.add_argument('--out')
    a = ap.parse_args()

    full = envelope(decode(a.song, a.start, a.end))
    low = envelope(decode(a.song, a.start, a.end, lowpass=160))  # kicks
    if len(full) < FPS * 4:
        sys.exit('The song (or the --from/--to stretch) is too short to find a beat.')
    onset = [f + 1.5 * l for f, l in zip(full, low)]

    # Hits are one frame wide, so blur them a little before measuring the tempo and where the grid starts.
    soft = [sum(onset[j] * (3 - abs(j - i)) for j in range(max(0, i - 2), min(len(onset), i + 3))) / 9 for i in range(len(onset))]
    lag = tempo(soft)
    beats = grid(soft, lag, onset)
    bar = max(range(4), key=lambda p: sum(low[b] for b in beats[p::4]))
    hits = sorted(sorted(range(len(onset)), key=lambda i: onset[i], reverse=True)[:200])
    picked = []
    for h in sorted(hits, key=lambda i: onset[i], reverse=True):
        if all(abs(h - p) > FPS * 0.4 for p in picked):
            picked.append(h)
        if len(picked) == 12:
            break

    sec = lambda f: round(f / FPS, 3)
    out = {
        'song': os.path.basename(a.song),
        'from': a.start,
        'bpm': round(60 * FPS / lag, 1),
        'beat_seconds': round(lag / FPS, 4),
        'beats': [sec(b) for b in beats],
        'downbeats': [sec(b) for b in beats[bar::4]],
        'hits': sorted(sec(h) for h in picked),
    }
    path = a.out or os.path.join(os.path.dirname(os.path.abspath(a.song)), 'beats.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    print(f"{out['bpm']} BPM, {len(out['beats'])} beats, {len(out['downbeats'])} bars -> {path}")
    print('first downbeats:', ', '.join(str(d) for d in out['downbeats'][:6]))


if __name__ == '__main__':
    main()

"""beats.py finds the tempo and the beats of a made-up drum track (needs ffmpeg)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

TOOLS = os.path.join(os.path.dirname(__file__), '..', 'tools')


@unittest.skipUnless(shutil.which('ffmpeg'), 'ffmpeg is needed')
class BeatsTest(unittest.TestCase):
    def make_track(self, folder, bpm, offset):
        beat = 60 / bpm
        # A kick on every beat and a quieter hat halfway between, starting at `offset`.
        expr = (f"if(gte(t,{offset}),"
                f"0.9*sin(2*PI*60*t)*exp(-40*mod(t-{offset},{beat}))"
                f"+0.25*sin(2*PI*6000*t)*exp(-120*mod(t-{offset}+{beat / 2},{beat})),0)")
        expr = expr.replace(',', '\\,')  # commas split filters in ffmpeg's -i lavfi
        path = os.path.join(folder, 'drums.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
                        f'aevalsrc={expr}:s=44100:d=20', path], check=True)
        return path

    def run_beats(self, song, out):
        subprocess.run([sys.executable, os.path.join(TOOLS, 'beats.py'), song, '--out', out],
                       check=True, capture_output=True)
        with open(out) as f:
            return json.load(f)

    def test_finds_tempo_and_beats(self):
        with tempfile.TemporaryDirectory() as d:
            song = self.make_track(d, 120, 0.3)
            b = self.run_beats(song, os.path.join(d, 'beats.json'))
            self.assertAlmostEqual(b['bpm'], 120, delta=1.5)
            # Every beat lands within 30 ms of a real kick.
            for t in b['beats'][1:-1]:
                k = (t - 0.3) / 0.5
                self.assertLess(abs(k - round(k)) * 0.5, 0.03, t)
            self.assertGreaterEqual(len(b['downbeats']), 9)
            self.assertEqual(len(b['hits']), 12)

    def test_slow_song(self):
        with tempfile.TemporaryDirectory() as d:
            song = self.make_track(d, 86, 0.1)
            b = self.run_beats(song, os.path.join(d, 'beats.json'))
            self.assertAlmostEqual(b['bpm'], 86, delta=1.5)


if __name__ == '__main__':
    unittest.main()

"""Tests for scripts/earshot_gate.py (parser + tool-failure handling). Run: python3 -m unittest discover -s tests -v"""
import json, os, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GATE = os.path.join(ROOT, 'scripts', 'earshot_gate.py')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import earshot_gate as eg  # noqa: E402

LAUNCH = """earshot critique: final_mix.wav (60.0 s) vs 7 reference films (bundled launch films)
VERDICT: launch-grade - 21 of 23 scored metrics in range (weighted 95%), 0 critical and 0 major issues.
FIX FIRST (most important first):
  1. [minor] realness is uncertain (p_real 0.69; real or pro-produced sound scores >= 0.77): find the synthetic layer
  2. [minor] nearly mono (side -21.8 dB vs mid; refs -14.5 dB .. -5.0 dB): use stereo music
SCORECARD                                      value   ok range                        ref median  status
  loudness integrated loudness             -14.0 LUFS   -16.0 LUFS .. -9.0 LUFS (web)   -14.8 LUFS  ok
  realness realness (p_real)                     0.69   >= 0.77 (realness model)                    low (minor)
  sync     onset on visual events +-100ms        100%   >= 45%                                 81%  ok
"""
CLOSE = """VERDICT: close - 20 of 23 scored metrics in range (weighted 88%), 0 critical and 1 major issues.
FIX FIRST (most important first):
  1. [major] too many salient hits (2.13/s, refs 0.10 /s .. 1.66 /s): keep the biggest for reveals
  2. [minor] nearly mono (side -20 dB vs mid)
"""
FAIL = """VERDICT: needs work - 20 of 23 scored metrics in range (weighted 84%), 1 critical and 1 major issues.
FIX FIRST (most important first):
  1. [critical] music is heard in only 33% of 5 s windows (refs 67% .. 100%): run one continuous track
  2. [major] 6 of 9 visual events have no onset
"""
STEM = """VERDICT: needs work - 18 of 23 scored metrics in range (weighted 70%), 1 critical and 1 major issues.
FIX FIRST (most important first):
  1. [critical] no music in any window: add a bed
  2. [major] mono voice (side -40 dB): use stereo
"""
BROKEN = "Traceback (most recent call last):\n  File ...\nModuleNotFoundError: No module named 'torch'\n"
MAJOR_LAUNCH = """VERDICT: launch-grade - 21 of 23 scored metrics in range (weighted 95%), 0 critical and 1 major issues.
FIX FIRST (most important first):
  1. [major] the final moment sits 7.2 LU below the body
"""


class Parse(unittest.TestCase):
    def test_launch_grade_passes(self):
        r = eg.parse_critique(LAUNCH)
        self.assertEqual(r['status'], 'PASS'); self.assertEqual(r['counts'], dict(critical=0, major=0, minor=2)); self.assertEqual(r['metrics_in_range'], [21, 23])
        self.assertTrue(any(row['name'].startswith('realness') for row in r['scorecard']))

    def test_close_is_close(self):
        self.assertEqual(eg.parse_critique(CLOSE)['status'], 'CLOSE')

    def test_launch_grade_with_a_major_is_not_a_pass(self):
        self.assertEqual(eg.parse_critique(MAJOR_LAUNCH)['status'], 'CLOSE')

    def test_critical_fails(self):
        r = eg.parse_critique(FAIL); self.assertEqual(r['status'], 'FAIL'); self.assertEqual(r['counts']['critical'], 1)

    def test_stem_ignores_expected_music_and_mono_findings(self):
        self.assertEqual(eg.parse_critique(STEM)['status'], 'FAIL')                 # as a mix it fails
        r = eg.parse_critique(STEM, stem=True)                                       # as a stem, those two are expected
        self.assertEqual(r['counts']['critical'], 0); self.assertEqual(r['counts']['major'], 0); self.assertNotEqual(r['status'], 'FAIL')
        self.assertEqual(len(r['notes']), 2)

    def test_broken_output_is_unavailable_never_pass(self):
        r = eg.parse_critique(BROKEN)
        self.assertEqual(r['status'], 'UNAVAILABLE'); self.assertFalse(r['ran']['critique']); self.assertIn('torch', r['notes'][0])
        self.assertEqual(eg.parse_critique('')['status'], 'UNAVAILABLE')

    def test_garbage_never_raises(self):
        for t in ('VERDICT:', 'VERDICT: ok - 1 of 2', '\x00\x01', 'FIX FIRST\n  1. [major]'):
            self.assertEqual(eg.parse_critique(t)['status'], 'UNAVAILABLE')


class Cli(unittest.TestCase):
    def run_gate(self, *argv, env=None):
        r = subprocess.run([sys.executable, GATE, *argv], capture_output=True, text=True, env=env)
        return r.returncode, r.stdout, r.stderr

    def test_parse_mode_exit_codes(self):
        d = tempfile.mkdtemp()
        for name, text, code in (('a', LAUNCH, 0), ('b', CLOSE, 2), ('c', FAIL, 1), ('d', BROKEN, 3)):
            p = os.path.join(d, name + '.txt'); open(p, 'w').write(text)
            self.assertEqual(self.run_gate('--parse', p)[0], code, name)

    def test_json_out(self):
        d = tempfile.mkdtemp(); p = os.path.join(d, 'a.txt'); open(p, 'w').write(LAUNCH); o = os.path.join(d, 'o.json')
        self.run_gate('--parse', p, '--out', o)
        j = json.load(open(o)); self.assertEqual(j['schema'], 'earshot_gate/1'); self.assertEqual(j['status'], 'PASS')

    def test_missing_earshot_binary_is_unavailable(self):
        d = tempfile.mkdtemp(); w = os.path.join(d, 'x.wav'); open(w, 'wb').write(b'RIFF')
        code, so, se = self.run_gate(w, env=dict(os.environ, PATH='/nonexistent'))
        self.assertEqual(code, 3); self.assertIn('UNAVAILABLE', so); self.assertIn('Do NOT report', so)

    def test_usage_errors(self):
        self.assertEqual(self.run_gate()[0], 3)
        self.assertEqual(self.run_gate('/nonexistent.wav')[0], 3)
        self.assertEqual(self.run_gate('--parse', '/nonexistent.txt')[0], 3)


if __name__ == '__main__':
    unittest.main()

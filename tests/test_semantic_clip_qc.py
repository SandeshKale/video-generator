"""Tests for scripts/semantic_clip_qc.py: every failure mode found while sweeping 144 clips. Run: python3 -m unittest discover -s tests -v"""
import json, os, shutil, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QC = os.path.join(ROOT, 'scripts', 'semantic_clip_qc.py')
IDS = ['warped_face_hands', 'floating_feet', 'contact_shadows', 'physics', 'likeness_logo_text', 'ultrarealism', 'temporal_morphing']
HAVE_FF = bool(shutil.which('ffmpeg'))


def ff(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True, stdin=subprocess.DEVNULL)


def run(*argv, env=None):
    r = subprocess.run([sys.executable, QC, *argv], capture_output=True, text=True, env=env)
    return r.returncode, r.stdout, r.stderr


def full_review(clip_path, name, ok=True, bad=None):
    import hashlib
    sha = hashlib.sha256(open(clip_path, 'rb').read()).hexdigest()
    items = {i: dict(ok=True, na=False, note='') for i in IDS}
    for b in (bad or []):
        items[b] = dict(ok=False, na=False, note='defect at 1.0 s')
    return {name: dict(reviewer='test', sha256=sha, items=items)}


@unittest.skipUnless(HAVE_FF, 'ffmpeg not installed')
class TestSemanticQC(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = tempfile.mkdtemp(prefix='qctest_')
        d = cls.d
        ff('-f', 'lavfi', '-i', 'testsrc2=size=320x568:rate=24:duration=3', '-pix_fmt', 'yuv420p', os.path.join(d, 'good.mp4'))
        ff('-f', 'lavfi', '-i', 'color=c=0x336699:size=320x568:rate=24:duration=4', '-pix_fmt', 'yuv420p', os.path.join(d, 'frozen.mp4'))
        ff('-f', 'lavfi', '-i', 'testsrc2=size=320x568:rate=24:duration=0.7', '-pix_fmt', 'yuv420p', os.path.join(d, 'short.mp4'))
        # moving 2 s then frozen 3 s (a clip whose used window is only the moving half)
        ff('-f', 'lavfi', '-i', 'testsrc2=size=320x568:rate=24:duration=2', '-pix_fmt', 'yuv420p', os.path.join(d, 'a.mp4'))
        ff('-f', 'lavfi', '-i', 'color=c=0x225588:size=320x568:rate=24:duration=3', '-pix_fmt', 'yuv420p', os.path.join(d, 'b.mp4'))
        with open(os.path.join(d, 'list.txt'), 'w') as lf:
            lf.write("file 'a.mp4'\nfile 'b.mp4'\n")
        ff('-f', 'concat', '-safe', '0', '-i', os.path.join(d, 'list.txt'), '-c', 'copy', os.path.join(d, 'halfstill.mp4'))
        for n in ('a.mp4', 'b.mp4', 'list.txt'):
            os.remove(os.path.join(d, n))
        with open(os.path.join(d, 'corrupt.mp4'), 'wb') as f:
            f.write(os.urandom(4096))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.d, ignore_errors=True)

    def one(self, name, *extra, review=None):
        out = tempfile.mkdtemp(dir=self.d)
        args = [os.path.join(self.d, name), '--out', out, *extra]
        if review is not None:
            rp = os.path.join(out, 'rev.json'); json.dump(review, open(rp, 'w')); args += ['--review', rp]
        code, so, se = run(*args)
        rep = json.load(open(os.path.join(out, 'semantic_qc.json')))
        return code, rep['results'][0], out

    def test_good_clip_without_review_is_pending_not_pass(self):
        code, r, _ = self.one('good.mp4')
        self.assertEqual(r['verdict'], 'PENDING_REVIEW'); self.assertEqual(code, 2)
        self.assertTrue(os.path.exists(r['contact_sheet']))

    def test_good_clip_with_complete_review_passes(self):
        code, r, _ = self.one('good.mp4', review=full_review(os.path.join(self.d, 'good.mp4'), 'good.mp4'))
        self.assertEqual(r['verdict'], 'PASS'); self.assertEqual(code, 0)

    def test_failed_review_item_is_reroll_with_reason(self):
        code, r, _ = self.one('good.mp4', review=full_review(os.path.join(self.d, 'good.mp4'), 'good.mp4', bad=['physics']))
        self.assertEqual(r['verdict'], 'RE-ROLL'); self.assertEqual(code, 1)
        self.assertTrue(any('defect at 1.0 s' in x for x in r['reasons']))

    def test_stale_review_is_pending(self):
        rev = full_review(os.path.join(self.d, 'good.mp4'), 'good.mp4'); rev['good.mp4']['sha256'] = '0' * 64
        _, r, _ = self.one('good.mp4', review=rev)
        self.assertEqual(r['verdict'], 'PENDING_REVIEW'); self.assertEqual(r['vision_review']['status'], 'stale')

    def test_incomplete_review_is_pending(self):
        rev = full_review(os.path.join(self.d, 'good.mp4'), 'good.mp4'); del rev['good.mp4']['items']['physics']
        _, r, _ = self.one('good.mp4', review=rev)
        self.assertEqual(r['verdict'], 'PENDING_REVIEW'); self.assertEqual(r['vision_review']['status'], 'incomplete')

    def test_frozen_clip_is_reroll_unless_allowed(self):
        code, r, _ = self.one('frozen.mp4', review=full_review(os.path.join(self.d, 'frozen.mp4'), 'frozen.mp4'))
        self.assertEqual(r['verdict'], 'RE-ROLL')
        code, r, _ = self.one('frozen.mp4', '--allow-static', review=full_review(os.path.join(self.d, 'frozen.mp4'), 'frozen.mp4'))
        self.assertNotEqual(r['verdict'], 'RE-ROLL')

    def test_short_window_clip_does_not_crash(self):
        """Regression: a 0.7 s clip made ffmpeg write no frame at the clamped end time and the verifier raised FileNotFoundError."""
        code, r, _ = self.one('short.mp4')
        self.assertIn(code, (0, 1, 2)); self.assertEqual(r['verdict'], 'PENDING_REVIEW')
        for k in ('start', 'mid', 'end'):
            self.assertTrue(os.path.getsize(r['frames'][k]) > 0)

    def test_corrupt_file_is_reroll_and_batch_continues(self):
        out = tempfile.mkdtemp(dir=self.d)
        batch = os.path.join(out, 'in'); os.makedirs(batch)
        shutil.copy(os.path.join(self.d, 'corrupt.mp4'), batch); shutil.copy(os.path.join(self.d, 'good.mp4'), batch)
        code, so, se = run(batch, '--out', os.path.join(out, 'o'))
        rep = json.load(open(os.path.join(out, 'o', 'semantic_qc.json')))
        v = {r['clip']: r['verdict'] for r in rep['results']}
        self.assertEqual(v['corrupt.mp4'], 'RE-ROLL'); self.assertEqual(v['good.mp4'], 'PENDING_REVIEW'); self.assertEqual(code, 1)

    def test_same_stem_different_extension_gets_separate_folders(self):
        """Regression: shot01.mp4 and shot01.webm shared one output folder and overwrote each other's sheet."""
        out = tempfile.mkdtemp(dir=self.d); batch = os.path.join(out, 'in'); os.makedirs(batch)
        shutil.copy(os.path.join(self.d, 'good.mp4'), os.path.join(batch, 'shot01.mp4'))
        ff('-i', os.path.join(self.d, 'good.mp4'), '-c:v', 'libvpx-vp9', '-b:v', '1M', os.path.join(batch, 'shot01.webm')) if shutil.which('ffmpeg') else None
        run(batch, '--out', os.path.join(out, 'o'))
        rep = json.load(open(os.path.join(out, 'o', 'semantic_qc.json')))
        sheets = [r['contact_sheet'] for r in rep['results']]
        self.assertEqual(len(sheets), 2); self.assertEqual(len(set(sheets)), 2)

    def test_same_stem_in_two_folders_recursive(self):
        out = tempfile.mkdtemp(dir=self.d)
        for sub in ('x', 'y'):
            os.makedirs(os.path.join(out, 'in', sub)); shutil.copy(os.path.join(self.d, 'good.mp4'), os.path.join(out, 'in', sub, '01.mp4'))
        run(os.path.join(out, 'in'), '--recursive', '--out', os.path.join(out, 'o'))
        rep = json.load(open(os.path.join(out, 'o', 'semantic_qc.json')))
        self.assertEqual(len({r['contact_sheet'] for r in rep['results']}), 2)

    def test_window_ignores_a_defect_outside_the_used_part(self):
        code, r, _ = self.one('halfstill.mp4', review=full_review(os.path.join(self.d, 'halfstill.mp4'), 'halfstill.mp4'))
        self.assertEqual(r['verdict'], 'RE-ROLL', 'whole clip has a 3 s frozen stretch')
        code, r, _ = self.one('halfstill.mp4', '--window', 'halfstill.mp4=0.0-1.8', review=full_review(os.path.join(self.d, 'halfstill.mp4'), 'halfstill.mp4'))
        self.assertEqual(r['verdict'], 'PASS'); self.assertEqual(r['used_window_s'], [0.0, 1.8])

    def test_bad_window_is_a_usage_error(self):
        code, so, se = run(os.path.join(self.d, 'good.mp4'), '--window', 'good.mp4=3-1', '--out', tempfile.mkdtemp(dir=self.d))
        self.assertEqual(code, 3)

    def test_usage_and_missing_input(self):
        self.assertEqual(run()[0], 3)
        self.assertEqual(run('/nonexistent/clip.mp4')[0], 3)
        empty = tempfile.mkdtemp(dir=self.d); self.assertEqual(run(empty)[0], 3)

    def test_missing_ffmpeg_fails_clearly(self):
        env = dict(os.environ, PATH='/nonexistent')
        code, so, se = run(os.path.join(self.d, 'good.mp4'), env=env)
        self.assertEqual(code, 3); self.assertIn('ffmpeg', se)


if __name__ == '__main__':
    unittest.main()

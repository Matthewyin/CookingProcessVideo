"""在临时工程中检验两种画幅、跨段冻结与无动效底片。"""
from contextlib import chdir
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from PIL import Image
from motion_layer import read, sha, write

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[2] / "scripts"


class Compose(unittest.TestCase):
    def test_chunks(self):
        for profile in ("cooking-9x16", "cooking-16x9"):
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as tmp, chdir(tmp):
                self.check_chunks(profile)

    def check_chunks(self, profile):
        python = [sys.executable, "-B"]
        subprocess.run([*python, HERE/"project.py", "init", ".", "--profile", profile], check=True)
        design = read("design-tokens.json")
        font = Path(os.environ["MOTION_TEST_FONT"])
        shutil.copyfile(font, font.name)
        design["subtitle"].update(font=font.name, size=32)
        design.update(contrastMin=4.5, colors=dict(outline="#202020", subtitle="#ffffff"))
        if profile == "cooking-16x9":
            design["safe"].update(subject=[36,80,1800,920], subtitle=[950,1030])
        write("design-tokens.json", design)
        canvas = design["canvas"]
        base = Image.new("RGB", (canvas["width"], canvas["height"]), "#29364a")
        write("assets/base.png", base)
        write("assets/job.json", dict(shots=["A"], start=0, end=6, cues={}, tracks=[
            dict(id="dot", kind="move", start=0, end=6, path="M300 400 L500 400"),
            dict(id="tag", kind="label", start=0, end=6, at=[500,600], text="备料")]))
        pack = subprocess.check_output([*python, SCRIPTS/"motion.py", "assets/job.json"], text=True).split()[-1]
        write("timeline_manifest.json", dict(shots=[
            dict(id="A", start=0, end=6, base="assets/base.png", motion=pack),
            dict(id="B", start=6, end=7, frames=["assets/base.png"])]))
        paths = dict(design="design-tokens.json", font=font.name, base="assets/base.png",
                     timeline="timeline_manifest.json", job="assets/job.json", pack=pack)
        manifest = read("render-manifest.json")
        manifest.update(total_frames=7, inputs={k:dict(path=p, sha256=sha(p)) for k,p in paths.items()},
                        chunks=[dict(id=n, start=a, end=b, depends=list(paths))
                                for n,a,b in [("C01",0,3), ("C02",3,7)]])
        write("render-manifest.json", manifest)
        env = dict(os.environ, GSAP_DIST="missing", CHROME_BIN="missing")
        cmd = [*python, SCRIPTS/"compose.py", "--chunk"]
        for chunk in manifest["chunks"]:
            args = [*cmd, chunk["id"]]
            frame = chunk["start"]
            preview = Path(subprocess.check_output([*args, "--frames", str(frame)], env=env, text=True).splitlines()[-1])
            expected = sha(preview/f"{frame:06}.png")
            out = Path(subprocess.check_output(args, env=env, text=True).splitlines()[-1])
            records = read(out/"frames.json")
            self.assertEqual(records["frames"][0]["sha256"], expected)
            self.assertEqual(records["readings"][pack+"/tag"], dict(fullFrames=6, hanPerSecond=8))
            self.assertEqual([r["globalFrame"] for r in records["frames"]], list(range(frame, chunk["end"])))
            for r in records["frames"]:
                f = r["globalFrame"]
                with Image.open(out/f"{f:06}.png") as im:
                    self.assertEqual(im.size, base.size)
                    if f == 6:
                        self.assertEqual(im.tobytes(), base.tobytes())
                    else:
                        self.assertNotEqual(im.getpixel((300+40*f,400)), base.getpixel((300+40*f,400)))
                    y,b = design["safe"]["subtitle"]
                    box = (0,y,im.width,b)
                    self.assertEqual(im.crop(box).tobytes(), base.crop(box).tobytes())
        for name in ("job", "pack", "font", "timeline", "base"):
            deps = manifest["chunks"][1]["depends"]
            deps.remove(name)
            write("render-manifest.json", manifest)
            result = subprocess.run([*cmd,"C02"], env=env, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("冻结", result.stderr)
            deps.append(name)


if __name__ == "__main__":
    unittest.main()

"""本机生成原生双幅测试帧，实测离线总装和内容包。"""
from contextlib import chdir
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT=Path(__file__).resolve().parents[1]
S=ROOT/"scripts"
sys.path.insert(0,str(S))
import cooking_matrix as matrix
from compose import text_tracks, validate_layout
from motion_layer import sha, read, write
from aspect_guard import check_wide


def item(name):
    return dict(path=name,sha256=sha(name))


def source(size,i):
    w,h=size
    img=Image.new("RGB",size,"#8c4231" if w>h else "#543521")
    dr=ImageDraw.Draw(img)
    for x in range(0,w,27 if w>h else 36):
        dr.line((x,0,x+75,h),fill="#c07923",width=3)
    y=(516 if w>h else 841)+i
    for x in ([360,1030,1630] if w>h else [540]):
        dr.ellipse((x-185,y-185,x+185,y+185),fill="#529654",outline="#f0dac9",width=16)
    return img


def make_project(fmt):
    with chdir(fmt):
        d=read("design-tokens.json")
        size=d["canvas"]["width"],d["canvas"]["height"]
        font="bold.otf"
        shutil.copyfile(Path.home()/"Library/Fonts/NotoSansSC-Bold.otf",font)
        d["subtitle"]["font"]=font
        d["colors"]=dict(subtitle="#ffffff",outline="#141414")
        write("design-tokens.json",d)
        paths=[f"food-{i}.png" for i in range(8)]
        for i,p in enumerate(paths):write(p,source(size,i))
        write("timeline_manifest.json",dict(shots=[dict(id="S1",start=0,end=8,frames=paths)],
            brand=dict(watermark="厨房"),occlusions=[[1,4,d["safe"]["watermark"]]],
            subtitle=[dict(start=0,end=8,text="切片")],safety=[dict(start=0,end=8,text="测温")]))
        mf=read("render-manifest.json")
        inputs=dict(design=item("design-tokens.json"))
        for p in [font,*paths,"timeline_manifest.json"]:inputs[p]=item(p)
        mf.update(inputs=inputs,total_frames=8,chunks=[dict(id="C01",start=0,end=8,depends=list(inputs))])
        write("render-manifest.json",mf)


class Cooking(unittest.TestCase):
    def setUp(self):
        self.enterContext(chdir(self.enterContext(tempfile.TemporaryDirectory())))
        subprocess.run([sys.executable,S/"cooking_matrix.py","init"],check=True)
        for fmt in ("9x16","16x9"):make_project(fmt)

    def test_dual_and_pack(self):
        subprocess.run([sys.executable,S/"compose.py","--master","v1"],check=True)
        for fmt in ("9x16","16x9"):
            root=Path(fmt)/"output/v1"
            qc=root/"qc.json"
            doc=read(qc)
            self.assertTrue(doc["passed"])
            self.assertEqual((doc["fps"],doc["total_frames"],doc["hide"]),(24,8,[[1,4]]))
            video=doc["watermark_video"]["file"]
            self.assertEqual(sha(video),doc["watermark_video"]["sha256"])
            self.assertNotEqual(sha(root/"clean.mp4"),sha(video))
        self.assertEqual(doc["wide"][0]["stretch"],"已比对同镜竖帧")
        with self.assertRaises(ValueError):matrix.master("v1")
        # 复用刚验收的短段，拼成超过 30 秒的本地章节样片，重新机检并签入实际摘要。
        for fmt in ("9x16","16x9"):
            folder=Path(fmt)/"output"
            matrix.ff("-stream_loop",92,"-i",folder/"v1/clean.mp4","-c","copy",folder/"long.mp4")
        folder=Path("16x9/output")
        clean=folder/"long.mp4"
        video=folder/"长样片-16x9-水印版.mp4"
        matrix.ff("-stream_loop",92,"-i",doc["watermark_video"]["file"],"-c","copy",video)
        qc=folder/"long.json"
        matrix.verify(qc,clean,video,read("16x9/design-tokens.json"),dict(shots=[dict(start=0,end=744)]),
                      744,Path("9x16/output/long.mp4"),[[1,4]],0)
        video=str(video)
        write("raw.png",source((1920,1080),0))
        cover=source((1920,1080),0)
        ImageDraw.Draw(cover).rectangle((86,155,600,245),fill="#dba450")
        write("cover.png",cover)
        Path("稿.md").write_text("记录操作。\n\n单独核对食安依据。")
        picture=dict(item("raw.png"),category="render",verified=True,caption="食材")
        job=dict(branch="cooking",version="v1",fixture=True,
                 xhs=dict(title="切配与火候",topics=["切配"],facts=dict(approved=True,rows=[]),cards=[]),
                 youtube=[dict(id="main-16x9",video=video,qc=str(qc),title="切配 Cutting",
                     chapters=[dict(frame=f,title="切片 Slice") for f in (0,263,504)],
                     description="观察切面。Check the cut.",credits=dict(collection="未使用",bgm="未使用",cc_by="未使用"),
                     contains_synthetic_media=True,synthetic_media_reason="合成演示",
                     cover=dict(path="cover.png",raw="raw.png",subject=[940,108,1810,923],titleBox=[85,150,866,930]))])
        for i,heading in enumerate(["食材","部位","切片","火候","配比","食安备忘"]):
            job["xhs"]["facts"]["rows"].append(dict(fact_id=str(i),detail="观察切面，另核温度。"))
            job["xhs"]["cards"].append(dict(item("raw.png"),fact_id=str(i),heading=heading))
        write("matrix.json",job)
        cmd=[sys.executable,S/"cooking_matrix.py","pack"]
        self.assertIsNone(matrix.article(Path.cwd(),job))
        self.assertFalse(Path("发布稿.md").exists())
        subprocess.run(cmd,check=True)
        self.assertFalse(Path("公众号长文").exists())
        self.assertNotIn("WECHAT_ARTICLE",Path("发布稿.md").read_text())
        cards=list(Path("小红书主题图文").glob("*/*.png"))
        self.assertEqual(len(cards),6)
        for p in cards:
            with Image.open(p) as im:self.assertEqual(im.size,(1200,1600))
        draft,=read("youtube-drafts.json")["drafts"]
        self.assertEqual((draft["fps"],draft["sha256"]),(24,sha(video)))
        job["article"]=dict(kind="voiceover",title="切配",approved=True,source=item("稿.md"),images=[picture],cover=picture)
        write("matrix.json",job)
        subprocess.run([*cmd,"--include-cooking"],check=True)
        self.assertEqual(len(list(Path("公众号长文").glob("*/article.html"))),1)
        self.assertEqual(Path("发布稿.md").read_text().count("WECHAT_ARTICLE_START"),1)
        valid=read(qc)
        for checks in ([],valid["wide"][:1],[dict(r,stretch_checked=False) for r in valid["wide"]]):
            write(qc,dict(valid,wide=checks))
            response=subprocess.run(cmd,capture_output=True,text=True)
            self.assertNotEqual(response.returncode,0)
            self.assertIn("机检" if not checks else "比对" if len(checks)==1 else "核验",response.stderr)
        write(qc,valid)
        self.assertEqual(draft["chapters"],
                         ["00:00 切片 Slice","00:10 切片 Slice","00:21 切片 Slice"])

    def test_single_wide(self):
        Path("single").mkdir()
        with chdir("single"):
            subprocess.run([sys.executable,S/"cooking_matrix.py","init","--aspect","16:9"],check=True)
            make_project(".")
            matrix.master("v1","16:9")
            report=read("output/v1/qc.json")
            self.assertTrue(report["passed"] and report["single_wide"])
            self.assertFalse(report["wide"][0]["stretch_checked"])
            matrix.check_wide_report(dict(qc="output/v1/qc.json",video=report["watermark_video"]["file"]))

    def test_reject_stretched_cli(self):
        def assemble(version,fmt):
            return subprocess.run([sys.executable,S/"compose.py","--master",version,"--aspect",fmt],
                                  cwd=fmt.replace(":","x"),capture_output=True,text=True)
        self.assertEqual(assemble("v1","9:16").returncode,0)
        self.assertEqual(assemble("v1","16:9").returncode,0)
        self.assertEqual(assemble("v2","9:16").returncode,0)
        with chdir("16x9"):
            mf=read("render-manifest.json")
            for i in range(8):
                name=f"food-{i}.png"
                write(name,source((1080,1920),i).resize((1920,1080)))
                mf["inputs"][name]=item(name)
            write("render-manifest.json",mf)
        result=assemble("v2","16:9")
        self.assertNotEqual(result.returncode,0)
        self.assertIn("拉伸",result.stderr)
        self.assertFalse(read("16x9/output/v2/qc.json")["passed"])
        self.assertNotEqual(assemble("v3","16:9").returncode,0)
        self.assertTrue(all(r["stretch_checked"] for r in read("16x9/output/v1/qc.json")["wide"]))

    def test_reject_padded_master(self):
        matrix.master("v1","9:16")
        with chdir("16x9"):
            frame=Image.new("RGB",(1920,1080))
            frame.paste(source((608,1080),0),(656,0))
            write("padded.png",frame)
            timeline=read("timeline_manifest.json")
            timeline["shots"]=[dict(id="S1",start=0,end=8,base="padded.png")]
            write("timeline_manifest.json",timeline)
            mf=read("render-manifest.json")
            for name in ("timeline_manifest.json","padded.png"):
                mf["inputs"][name]=item(name)
            mf["chunks"][0]["depends"]=list(mf["inputs"])
            write("render-manifest.json",mf)
            with self.assertRaisesRegex(ValueError,"侧翼"):matrix.master("v1","16:9")
            self.assertFalse(read("output/v1/qc.json")["passed"])

    def test_reject(self):
        p=source((1080,1920),0)
        w=source((1920,1080),0)
        with self.assertRaisesRegex(ValueError,"拉伸"):check_wide(p.resize(w.size),p)
        for fake in [w.filter(ImageFilter.GaussianBlur(30)),Image.new("RGB",w.size),Image.new("RGB",w.size,"#d7cba4")]:
            fake.paste(p.resize((608,1080)),(656,0))
            with self.assertRaises(ValueError):check_wide(fake,p)
        with chdir("16x9"):
            t=read("timeline_manifest.json")
            d=read("design-tokens.json")
            face=ImageFont.truetype("bold.otf",36)
            t["safety"][0]["end"]=1
            with self.assertRaisesRegex(ValueError,"超限"):text_tracks(t,d,8,face)
            d["safe"]["subtitle"]=[930,1030]
            with self.assertRaises(ValueError):validate_layout(d)
        with chdir("9x16"):
            subprocess.run([sys.executable,S/"compose.py","--chunk","C01","--frames","2"],check=True)
            subprocess.run([sys.executable,S/"compose.py","--master","v1","--aspect","9:16"],check=True)
            self.assertTrue(read("output/v1/qc.json")["passed"])

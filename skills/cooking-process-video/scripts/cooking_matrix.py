"""烹饪双机位本地总装、机检与多端草稿包。"""
import argparse
from contextlib import chdir
from pathlib import Path
import re
import subprocess
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

PUBLIC=Path(__file__).resolve().parents[1]/"references/video-production/scripts"
sys.path.insert(0,str(PUBLIC))
import aspect_guard
from matrix_io import load_job
from matrix_content import video_info, xhs_cards, youtube_pack
from motion_layer import inside, intersects, local, read, require, sha, write
from reel_media import probe, run
from compose import compose, contrast, validate_layout


ENCODE=["-c:v","libx264","-preset","fast","-crf","15","-pix_fmt","yuv420p",
        "-color_range","tv","-colorspace","bt709","-color_primaries","bt709",
        "-color_trc","bt709","-video_track_timescale","24000","-movflags","+faststart"]


def projects(aspect):
    if aspect:
        return [(Path("."),aspect.replace(":","x"))]
    return [(local(name),name) for name in ("9x16","16x9")]


def ff(*args):
    run("ffmpeg","-nostdin","-v","error","-xerror","-n",*args)


def watermark(d,timeline,folder,n):
    brand=timeline["brand"]
    box=d["safe"]["watermark"]
    x,y,r,b=box
    hide=list(brand.get("hide",[]))
    for a,z,rect in timeline.get("occlusions",[]):
        require(inside(rect,[0,0,d["canvas"]["width"],d["canvas"]["height"]]) and 0<=a<z<=n,
                "动态避让包络无效")
        if intersects(rect,box):hide.append([a,z])
    visible=np.ones(n,bool)
    for a,z in hide:
        require(type(a)==type(z)==int and 0<=a<z<=n,"水印避让帧越界")
        visible[a:z]=False
    require(visible.any(),"水印不可全程隐藏")
    mask=Image.new("RGBA",(r-x,b-y))
    face=ImageFont.truetype(str(local(d["subtitle"]["font"])),32)
    text=brand["watermark"]
    fg,bg=d["colors"]["subtitle"],d["colors"]["outline"]
    require(text.strip() and contrast(fg,bg)>=max(4.5,d["contrastMin"]),"水印文字或对比度不符")
    pos=(mask.width-4,mask.height//2)
    draw=ImageDraw.Draw(mask)
    require(inside(draw.textbbox(pos,text,anchor="rm",font=face,stroke_width=2),[0,0,*mask.size]),"水印越界")
    draw.text(pos,text,anchor="rm",font=face,fill=fg,stroke_width=2,stroke_fill=bg)
    write(folder/"mark.png",mask)
    # 对连续遮挡求并集，避免把逐帧包络直接拼成长命令。
    edges=np.flatnonzero(np.diff(np.r_[True,visible,True])).tolist()
    ranges=list(zip(edges[::2],edges[1::2]))
    enable="*".join(f"not(between(n,{a},{z-1}))" for a,z in ranges) or "1"
    video=folder/('烹饪-'+d["profile"].split("-")[-1]+'-水印版.mp4')
    ff("-i",folder/"clean.mp4","-i",folder/"mark.png","-filter_complex",
       f"[0:v][1:v]overlay={x}:{y}:enable='{enable}'[v]","-map","[v]","-map","0:a?","-c:a","copy",*ENCODE,video)
    return video,ranges,int(visible.argmax())


def single_wide_project():
    if Path("9x16").exists() or (Path.cwd().name=="16x9" and Path("../9x16").exists()):
        return False
    if not Path("render-manifest.json").is_file():return False
    mf=read("render-manifest.json")
    return mf.get("profile")=="cooking-16x9" and mf.get("aspect")=="16:9"


def grid(timeline):
    return [[s.get("id"),s["start"],s["end"]] for s in timeline["shots"]]


def paired_master(version):
    folder=local(Path("9x16/output")/version)
    path=local(folder/"clean.mp4")
    qc=local(folder/"qc.json")
    require(path.is_file() and qc.is_file(),"缺少同工程同版本的 9x16 母版或机检报告")
    doc=read(qc)
    require(doc.get("passed") is True and not doc.get("errors") and doc["profile"]=="cooking-9x16"
            and doc.get("shots") and doc["main_video"]["sha256"]==sha(path),
            "配对竖版未通过机检、缺少镜头记录或母版已变更")
    return path,doc


def inspect(clean,marked,d,timeline,n,portrait,ranges,visible):
    checks=[]
    wide=d["profile"]=="cooking-16x9"
    if wide:
        require(portrait is not None or single_wide_project(),"缺少同镜竖版，禁止跳过拉伸比对")
        require(timeline["shots"],"缺少同镜代表帧")
        if portrait is not None:require(video_info(portrait,False,24)==n,"竖版对照帧数不符")
    audio=[]
    for video in (clean,marked):
        require(video_info(video,wide,24)==n,"总帧数错误")
        streams=probe(video,24,n)
        require(len(streams)==int(bool(timeline.get("audio"))),"音轨数异常")
        if streams:
            audio.append(run("ffmpeg","-v","error","-i",video,"-map","0:a","-c","copy","-f","md5","-"))
        if wide:
            for shot in timeline["shots"]:
                f=shot.get("guard_frame",(shot["start"]+shot["end"])//2)
                require(shot["start"]<=f<shot["end"],"构图代表帧不在本镜")
                result=aspect_guard.check_wide(video,portrait,frame=f)
                checked=result["stretch"]=="已比对同镜竖帧"
                require(result["passed"] is True and (portrait is None or checked),"同镜竖帧拉伸比对未通过")
                checks.append(dict(result,file=str(video),stretch_checked=checked))
    require(len(set(audio))<=1,"水印版音频不一致")
    box=d["safe"]["watermark"]
    for f in [visible,*[a for a,b in ranges]]:
        a,b=[np.asarray(aspect_guard.frame_image(p,f).crop(box),dtype="int16") for p in (clean,marked)]
        ink=int((np.abs(a-b).mean(axis=2)>24).sum())
        require((ink>=40)==(f==visible),f"水印显隐复核失败 F{f}")
    return checks


def assemble(folder,fmt):
    subprocess.run([sys.executable,PUBLIC/"project.py","check","."],check=True)
    d=read("design-tokens.json")
    validate_layout(d)
    require(d["profile"]=="cooking-"+fmt,"冻结机位与画幅不符")
    mf=read("render-manifest.json")
    timeline=read("timeline_manifest.json")
    lines=[]
    for i,chunk in enumerate(mf["chunks"]):
        source=compose(chunk["id"])
        part=folder/f"chunk-{i:03}.mp4"
        ff("-framerate","24","-start_number",chunk["start"],"-i",source/"%06d.png",
           "-frames:v",chunk["end"]-chunk["start"],"-an","-vf","scale=in_range=full:out_color_matrix=bt709:out_range=tv",
           *ENCODE,part)
        lines.append(f"file '{part.name}'")
    playlist=folder/"concat.txt"
    playlist.write_text("\n".join(lines)+"\n")
    sound=["-an"]
    if timeline.get("audio"):
        track=local(timeline["audio"])
        require(any(item["path"]==str(track) for item in mf["inputs"].values()),"混音母带未冻结")
        sound=["-i",track,"-map","0:v","-map","1:a:0","-c:a","aac","-ar","48000","-ac","2","-b:a","256k",
               "-af","apad","-t",mf["total_frames"]/24]
    ff("-f","concat","-safe","1","-i",playlist,*sound,"-c:v","copy","-movflags","+faststart",folder/"clean.mp4")
    marked,ranges,first=watermark(d,timeline,folder,mf["total_frames"])
    subprocess.run([sys.executable,PUBLIC/"project.py","check","."],check=True)
    return marked.name,d,timeline,mf["total_frames"],ranges,first


def verify(qc,clean,video,d,timeline,n,portrait,ranges,first):
    version=Path(qc).parent.name
    if d["profile"]=="cooking-16x9" and re.fullmatch(r"v[1-9]\d*",version) and not single_wide_project():
        expected,paired=paired_master(version)
        require(portrait is None or Path(portrait).resolve()==expected.resolve(),"竖母版不属于同工程同版本")
        require(paired["shots"]==grid(timeline) and paired["total_frames"]==n,"双机位镜头或全局帧不同步")
        portrait=expected
    digest=sha(video)
    ref=dict(file=str(portrait),sha256=sha(portrait)) if portrait is not None else None
    checks=inspect(clean,video,d,timeline,n,portrait,ranges,first)
    require(digest==sha(video),"机检期间水印文件改变")
    if ref:require(ref["sha256"]==sha(portrait),"机检期间竖版对照文件改变")
    write(qc,dict(passed=True,errors=[],profile=d["profile"],fps=24,total_frames=n,wide=checks,
          shots=grid(timeline),portrait_video=ref,single_wide=bool(checks and not ref),
          hide=ranges,main_video=dict(file=str(clean),sha256=sha(clean)),
          watermark_video=dict(file=str(video),sha256=digest)))


def master(version,aspect=None):
    require(re.fullmatch(r"v[1-9]\d*",version),"请输入 v 加正整数")
    targets=projects(aspect)
    if aspect:
        fmt=aspect.replace(":","x")
        if Path.cwd().name==fmt and Path("../"+("9x16" if fmt=="16x9" else "16x9")).is_dir():
            # 以共同片目录为基准，单独补做时仍写入可供同版打包的相对路径。
            with chdir(".."):
                return master(version,aspect)
        if Path(fmt).is_dir():targets=[(local(fmt),fmt)]
    root=local("output/"+version)
    for project,_ in targets:
        require(project.is_dir(),"缺少原生机位工程 "+str(project))
        require(not (project/root).exists(),"请递增版本，不能覆盖旧母版")
    for project,fmt in targets:
        portrait=None
        if fmt=="16x9" and not (aspect=="16:9" and project==Path(".") and single_wide_project()):
            portrait,_=paired_master(version)
        folder=local(project/root)
        folder.mkdir(parents=True)
        clean=folder/"clean.mp4"
        qc=folder/"qc.json"
        try:
            with chdir(project):
                name,d,timeline,n,ranges,first=assemble(root,fmt)
            video=folder/name
            verify(qc,clean,video,d,timeline,n,portrait,ranges,first)
            print(qc)
        except Exception as exc:
            write(qc,dict(passed=False,errors=[str(exc)]))
            raise


def check_wide_report(row):
    report=read(row["qc"])
    wide=report.get("wide")
    shots=report.get("shots")
    require(report.get("passed") is True and not report.get("errors") and report.get("profile")=="cooking-16x9"
            and wide and shots and report["watermark_video"]["file"]==row["video"],"缺少横版机检记录")
    single=report.get("single_wide") is True
    if single:
        require(single_wide_project(),"双幅工程禁止单横屏豁免")
    else:
        ref=report.get("portrait_video")
        require(ref and sha(local(ref["file"]))==ref["sha256"],"同镜竖版机检依据缺失或已变更")
    require(len(wide)==2*len(shots),"缺少母版或水印版的同镜比对")
    for i,(_,a,b) in enumerate(shots):
        clean,marked=wide[i],wide[i+len(shots)]
        require(clean["file"]==report["main_video"]["file"] and marked["file"]==row["video"]
                and a<=clean["frame"]==marked["frame"]<b and all(r.get("passed") is True and
                (single or (r.get("stretch_checked") is True and r.get("stretch")=="已比对同镜竖帧"))
                for r in (clean,marked)),"横版母版和水印版的同镜拉伸核验不完整")


def article(project,job,include_cooking=False,draft=False):
    if not include_cooking:
        require(not draft,"烹饪长文需显式 --include-cooking")
        return None
    from wechat_article import build_article
    return build_article(project,job,include_cooking=True,draft=draft)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action",choices=("init","pack"))
    cli.add_argument("--aspect",choices=("9:16","16:9"))
    cli.add_argument("--input",default="matrix.json")
    cli.add_argument("--include-cooking",action="store_true")
    cli.add_argument("--draft",action="store_true")
    args=cli.parse_args()
    if args.action=="init":
        for folder,fmt in projects(args.aspect):
            folder.mkdir(exist_ok=True)
            manifest=folder/"render-manifest.json"
            created=not manifest.exists()
            subprocess.run([sys.executable,PUBLIC/"project.py","init",folder,"--profile","cooking-"+fmt],check=True)
            if created:
                write(manifest,dict(read(manifest),aspect=args.aspect or "dual"))
        return
    project=Path.cwd()
    job=load_job(project,args.input)
    require(job["branch"]=="cooking","须使用烹饪分发清单")
    require(not args.draft or args.include_cooking,"先明确启用烹饪长文")
    for row in job["youtube"]:check_wide_report(row)
    print(xhs_cards(project,job))
    print(youtube_pack(project,job))
    path=article(project,job,args.include_cooking,args.draft)
    if path:print(path)


if __name__=="__main__":
    main()

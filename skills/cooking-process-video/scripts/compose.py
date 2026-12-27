"""在已冻结的烹饪项目中按全局帧合成原生画幅，保留独立食安轨。"""
import argparse
from pathlib import Path
import re
import subprocess
import sys
from PIL import Image, ImageFont, ImageColor, ImageDraw
import json

PUBLIC=Path(__file__).resolve().parents[1]/"references/video-production/scripts"
sys.path.insert(0,str(PUBLIC))
from motion_layer import bind, key, local, overlay, package, read, require, sha, validate_design, write


def contrast(fg,bg):
    def luminance(color):
        rgb=[v/255 for v in ImageColor.getrgb(color)]
        require(len(rgb)==3,"须用不透明字色和衬底")
        return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)
                   for w,v in zip((.2126,.7152,.0722),rgb))
    a,b=sorted([luminance(fg),luminance(bg)])
    return (b+.05)/(a+.05)


def text_tracks(timeline,d,total,face):
    tracks={}
    style=d["subtitle"]
    x1,x2=style["xBounds"]
    y1,y2=d["safe"]["subtitle"]
    colors=d["colors"]
    for kind in ("subtitle","safety"):
        end=0
        for row in timeline.get(kind,[]):
            a,b,text=row["start"],row["end"],row["text"]
            require(type(a)==type(b)==int and end<=a<b<=total and len(text.splitlines())==1 and text.strip(),"字幕或食安轨非法")
            end=b
            require(len(re.findall("[一-鿿]",text))*24/(b-a)<=min(12,style["hanPerSecondMax"]),"字幕或食安轨读速超限")
            fill,edge=colors["subtitle"],colors["outline"]
            require(contrast(fill,edge)>=max(4.5,d["contrastMin"]),"字幕对比度不足")
            dual=bool(timeline.get("safety") and timeline.get("subtitle"))
            middle=(y1+y2)//2
            top,bottom=((y1,middle) if kind=="subtitle" else (middle,y2)) if dual else (y1,y2)
            for px in range(face.size,style["minSize"]-1,-1):
                font=face.font_variant(size=px)
                # ls/ms 的 s 表示字母基线，按带描边的墨迹框调整实际基线。
                stroke=1 if dual and bottom-top<=35 else 2
                l,t,r,h=font.getbbox(text,anchor="ms",stroke_width=stroke)
                x,y=(x1+x2)//2,(top+bottom-t-h)//2
                if x1<=x+l<x+r<=x2 and top<y+t<y+h<bottom:break
            else:raise ValueError("字幕或食安双行净空不足")
            for f in range(a,b):
                tracks.setdefault(f,[]).append(((x,y),text,font,fill,edge,stroke))
    return tracks


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--chunk")
    mode.add_argument("--master",metavar="vN",help="双机位总装，默认读取 9x16 和 16x9")
    parser.add_argument("--aspect",choices=("9:16","16:9"),help="只总装指定画幅，双幅工程横版须有同版本竖母版")
    parser.add_argument("--frames",help="抽帧预演，逗号分隔的全局帧号")
    args=parser.parse_args()
    if args.master:
        if args.frames:parser.error("母版须使用全部冻结帧")
        from cooking_matrix import master
        try:
            return master(args.master,args.aspect)
        except (ValueError,OSError,KeyError) as exc:
            parser.error(str(exc))
    if args.aspect:parser.error("--chunk 直接使用本机位的冻结画幅")
    subprocess.run([sys.executable,PUBLIC/"project.py","check","."],check=True)
    print(compose(args.chunk,args.frames))


def compose(chunk_id,selection=None):
    d=read("design-tokens.json")
    validate_design(d,"cooking")
    mf=read("render-manifest.json")
    chunk=next(c for c in mf["chunks"] if c["id"]==chunk_id)
    require(re.fullmatch(r"[\w-]+",chunk_id),"段号错误")
    inputs={mf["inputs"][k]["path"]:mf["inputs"][k]["sha256"] for k in chunk["depends"]}
    require("timeline_manifest.json" in inputs,"本段未冻结源帧映射")
    timeline=read("timeline_manifest.json")
    a,b=chunk["start"],chunk["end"]
    frames=[int(f) for f in selection.split(",")] if selection else range(a,b)
    require(all(a<=f<b for f in frames),"抽帧超出本段")
    size=(d["canvas"]["width"],d["canvas"]["height"])
    font=local(d["subtitle"]["font"])
    require(str(font) in inputs,"本段未冻结字体文件")
    face=ImageFont.truetype(str(font),d["subtitle"]["size"])
    if timeline.get("subtitle") or timeline.get("safety"):
        validate_layout(d)
    tracks=text_tracks(timeline,d,mf["total_frames"],face) if timeline.get("subtitle") or timeline.get("safety") else {}
    shots={}
    readings={}
    for s in timeline["shots"]:
        if s["end"]<=a or s["start"]>=b:continue
        paths=set([s["base"]] if "base" in s else s["frames"])
        require("base" in s or len(s["frames"])==s["end"]-s["start"],"源帧映射不完整")
        if "motion" in s:
            paths.update(bind(s,"cooking"))
            job=package(s["motion"])["job"]
            for t in job["tracks"]:
                if t["kind"]!="label":continue
                colors=d["colors"]
                require(contrast(colors.get("annotation") or colors["subtitle"],colors["outline"])>=max(4.5,d["contrastMin"]),"短签对比度不足")
                start,end=[job.get("cues",{}).get(t[k],t[k]) for k in ("start","end")]
                require(not t.get("anchors") or all(v is not None for v in t["anchors"][start-job["start"]:end-job["start"]]),"间断短签须拆轨核算读速")
                require(not t.get("part"),"烹饪动效不使用三维编号图")
                spans=[(max(start,u["start"]),min(end,u["end"])) for u in timeline["shots"] if u.get("motion")==s["motion"] and u["start"]<end and u["end"]>start]
                require(spans and spans[0][0]==start and spans[-1][1]==end and all(l[1]==r[0] for l,r in zip(spans,spans[1:])),"短签跨镜缺失")
                speed=len(re.findall("[一-鿿]",t["text"]))*24/(end-start)
                require(speed<=min(12,d["subtitle"]["hanPerSecondMax"]),"短签满亮读速超限")
                readings[s["motion"]+"/"+t["id"]]=dict(fullFrames=end-start,hanPerSecond=speed)
        require(paths<=inputs.keys(),"本段缺少冻结输入 "+str(paths-inputs.keys()))
        for f in range(max(a,s["start"]),min(b,s["end"])):
            require(f not in shots,"工序镜头重叠")
            shots[f]=s
    require(len(shots)==b-a,"工序时间轴缺帧")
    folder=local("render/motion-cooking")/chunk_id/key([a,b,inputs,sha(__file__),sha(PUBLIC/"motion_layer.py")])
    records=[]
    for f in frames:
        s=shots[f]
        src=s["base"] if "base" in s else s["frames"][f-s["start"]]
        with Image.open(local(src)) as image:
            require(image.size==size and image.mode=="RGB" and image.format=="PNG","仅接受已正确转换的原生 RGB PNG")
            im=image.copy()
        info=overlay(im,s["motion"],f,face) if "motion" in s else None
        for pos,text,font,fill,edge,stroke in tracks.get(f,[]):
            ImageDraw.Draw(im).text(pos,text,anchor="ms",font=font,fill=fill,stroke_width=stroke,stroke_fill=edge)
        out=folder/f"{f:06}.png"
        write(out,im)
        records.append(dict(globalFrame=f,chunkFrame=f-a,source=src,layer=info,sha256=sha(out)))
    if not selection:
        write(folder/"frames.json",dict(frames=records,readings=readings))
    return folder


def validate_layout(d):
    validate_design(d,"cooking")
    preset=json.loads((PUBLIC.parent/"templates/design-tokens.json").read_text())[d["profile"]]
    s=d["subtitle"]
    require(d["safe"]==preset["safe"] and d["contrastMin"]>=4.5 and
            s["xBounds"]==preset["subtitle"]["xBounds"] and s["dualBaseline"]=="alphabetic" and
            s["size"]>=s["minSize"]>=preset["subtitle"]["minSize"] and 0<s["hanPerSecondMax"]<=12,
            "五区构图、字母基线、字号、对比度或读速不符合本画幅规范")


if __name__=="__main__":
    main()

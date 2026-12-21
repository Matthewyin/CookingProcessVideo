"""在已冻结的烹饪项目中按全局帧合成原生画幅，保留独立食安轨。"""
import argparse
from pathlib import Path
import re
import subprocess
import sys
from PIL import Image, ImageFont

PUBLIC=Path(__file__).resolve().parents[1]/"references/video-production/scripts"
sys.path.insert(0,str(PUBLIC))
from motion_layer import bind, key, local, overlay, package, read, require, sha, validate_design, write


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chunk",required=True)
    parser.add_argument("--frames",help="抽帧预演，逗号分隔的全局帧号")
    args=parser.parse_args()
    subprocess.run([sys.executable,PUBLIC/"project.py","check","."],check=True)
    d=read("design-tokens.json")
    validate_design(d,"cooking")
    mf=read("render-manifest.json")
    chunk=next(c for c in mf["chunks"] if c["id"]==args.chunk)
    require(re.fullmatch(r"[\w-]+",args.chunk),"段号错误")
    inputs={mf["inputs"][k]["path"]:mf["inputs"][k]["sha256"] for k in chunk["depends"]}
    require("timeline_manifest.json" in inputs,"本段未冻结源帧映射")
    timeline=read("timeline_manifest.json")
    a,b=chunk["start"],chunk["end"]
    frames=[int(f) for f in args.frames.split(",")] if args.frames else range(a,b)
    require(all(a<=f<b for f in frames),"抽帧超出本段")
    size=(d["canvas"]["width"],d["canvas"]["height"])
    font=local(d["subtitle"]["font"])
    require(str(font) in inputs,"本段未冻结字体文件")
    face=ImageFont.truetype(str(font),d["subtitle"]["size"])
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
    folder=local("render/motion-cooking")/args.chunk/key([a,b,inputs,sha(__file__),sha(PUBLIC/"motion_layer.py")])
    records=[]
    for f in frames:
        s=shots[f]
        src=s["base"] if "base" in s else s["frames"][f-s["start"]]
        with Image.open(local(src)) as image:
            require(image.size==size and image.mode=="RGB" and image.format=="PNG","仅接受已正确转换的原生 RGB PNG")
            im=image.copy()
        info=overlay(im,s["motion"],f,face) if "motion" in s else None
        out=folder/f"{f:06}.png"
        write(out,im)
        records.append(dict(globalFrame=f,chunkFrame=f-a,source=src,layer=info,sha256=sha(out)))
    if not args.frames:
        write(folder/"frames.json",dict(frames=records,readings=readings))
    print(folder)


if __name__=="__main__":
    main()

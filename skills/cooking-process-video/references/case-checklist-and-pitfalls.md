# 烹饪过程视频制作 · 实战反例复查表与确定性核验速查

`cooking-process-video v1.5` 配套参考。第一节保留炸酱面与铜锅涮羊肉横屏案例，第二节为通用核验命令，第三节为视频号、小红书原生 9:16 专项，第四节为双画幅工序、动效与对账。案例帧号从 0 起算。

---

## 一、双项目反例复查矩阵

### 1.1 《老北京炸酱面 v2》反例复查（4 项）

| 编号 | 历史实战反例与出处版本 | 事实与根因界定 | 前置拦截阶段与具体防线 |
| --- | --- | --- | --- |
| Z1 | **起始状态错**（`v0.1` 复查 / `REVIEW-sample-noodles-v2-planA-final.md`）：空锅阶段锅底提前出现肉丁，Plan A 终验整改为空锅后进料 | **已证实事实**：空锅先有肉丁；**常见风险/推测原因**：分镜未锁死空态边界或后序参考图泄漏（当次未做单独对照） | **Step 2 逐镜表 + Step 3 首尾参考图禁泄**：逐镜写死「动作前」空态/满态边界；首帧及参考图严禁带入后序成菜或入料状态。 |
| Z2 | **中间动作反向**（旧稿 / `REVIEW-sample-noodles-v2-planA-final.md`）：码菜阶段菜丁反向上飘，Plan A 复检 `s3/s4` 确认自上而下落定 | 首尾帧插值缺少下落重力约束；**流程风险**：未对动作中段抽帧核查 | **Step 2 动作方向列 + Step 3 四态抽帧**：明确区分**自由下落重力方向**与**受工具托举上行**；高难动作优先试拍并排核对「起始、最大位移、接触、落定」四态。 |
| Z3 | **窄屏裁切与网页对比度不足**（`REVIEW-sample-noodles-v2-final.md` 手机七幕裁切；`REVIEW-sample-noodles-v2-final-v2.md` `1440×900` 桌面网页第 04/06 幕副文案实测 `4.122:1` / `4.267:1`；`REVIEW-sample-noodles-v2-planA-final.md` 修后双端 44 组均 `≥ 4.5:1`） | 未同步锁定目标视口安全区，也未对实际文字笔画量化对比度 | **Step 2/5 多视口与实笔画对比度门禁**：按横屏、移动端竖屏或网页嵌入目标视口分别验收主体完整度，并对实际文字笔画测量项目指定对比度阈值（如 `≥ 4.5:1`）。 |
| Z4 | **水印与勺柄碰撞风险**（`REVIEW-sample-noodles-v2-watermark.md`）：压制前预检发现勺柄扫过拟设水印区，通过动态避让使水印终审 `F383–527` 连续 145 帧实现 **0 压勺** | 静态角标未避开动态工具运动包络 | **Step 5 派生版水印包络检查**：水印从无水印母版另出派生版，播放经过锅沿、手势、筷尖与勺柄的时段逐段核查遮挡。 |

### 1.2 《老北京铜锅涮羊肉 v2→v3》全链路实战反例复查（7 类）

| 编号 | 历史实战反例、实测证据与出处版本 | 事实与根因界定 | 前置拦截阶段与具体防线 |
| --- | --- | --- | --- |
| S1 | **静态源镜头占比过高呈 PPT 感**（`REVIEW-V3-PLAN.md`，v2）：13 个静态源镜头覆盖 `1072/1694` 帧（`63.3%`，属素材/镜头归类占比，非逐像素冻结统计），观感偏幻灯片 | 未将图谱与配料模块纳入 24fps 程序化动效路线 | **Phase 0 反 PPT 原则 + Step 3 程序化动效**：开题锁「程序化 24fps 动效 + 真实流体/动作视频」混合架构，并经逐帧核验实现零穿模与主体持续运动。 |
| S2 | **深层解剖错贴与工作态器具构造失真**（`REVIEW-V3-DEEPSEEK-FACTCHECK.md` / `REVIEW-V3-GATE3A.md`）：内侧部位（里脊/磨裆/黄瓜条）误标体表；`v2 k07` 为冷态爆炸图（允许分离，但未表达装回后的承托关系）；`v3 k202` 工作态初审切开了盛汤外环前沿（该帧炉箅已入座承托边） | 缺少基于解剖与专利文献的工作态空间/力学建模 | **Step 1 真实解剖与器具工作态原理**：内侧部位强制翻面或局部剖视窗+虚线投影；区分冷态爆炸图与工作态剖视，工作态剖视严格建模承台、分层与密封容器边界。 |
| S3 | **局部小标题瞬闪导致读速爆表**（`REVIEW-V3-GATE2-R2.md` / `REVIEW-V3-GATE2-R3.md`）：门禁二 R2 五处局部解剖窗小标题仅满亮 9 帧、6–8 字（24fps），实测 `16.00–21.33 字/秒`；幕一五个窗题、十二条主签及食安尾签经 `REVIEW-V3-GATE2-R3.md` 核销通过 | 仅核算主标题读速，漏算短曝光局部窗题的实际满亮帧数 | **Step 2 全文本满亮读速硬上限**：每个独立文字区均按实际满亮帧数实测，硬控 `≤ 12.0 汉字/秒`；短曝光窗口取消文字、信息并入常驻主签。 |
| S4 | **沸泡冻住、筷柄诱发补手与尾段趋稳**（`REVIEW-STEP3B-S05.md` / `EXEC-shuan-yangrou-step3b-s05-retake.md` / `REVIEW-V3-FINAL.md` / `REVIEW-V3-FINAL-R2.md`）：① `v04` 同图锁尾帧致前汤区 6 时刻与 F0 灰度相关系数 `0.973–0.994`（`REVIEW-V3-FINAL-R2.md` 换自由沸腾底片后降至 `0.758–0.887`）；② `s05` 两次出现握筷手；③ `s05` 初拍帧差 `0.21`（`REVIEW-STEP3B-S05.md`），重拍 `F47–71` 锅区帧差中位 `0.203`（`EXEC-shuan-yangrou-step3b-s05-retake.md`，F48 附近趋稳、尾段仍有脉冲） | 同图尾帧冻结流体；筷柄截在画内触发握持先验；短片尾段易趋稳收敛 | **Step 3 AI 视频三条实证规律**：连续沸腾改单首帧自由运动+局部内沿遮罩循环；工具柄延出画外或允许自然握持；用 ROI 帧差区分尾段趋稳与全帧静止，必要时裁尾并复算读速。 |
| S5 | **同机位跨幕亮跳与 Canvas 椭圆裁切斜界**（`REVIEW-V3-FINAL.md` / `R2` / `R5`）：① 初版 `F971→972` 左下木面灰度 `28.33→55.13`（OpenCV 初版小框）；R2 经去 PNG 标签与校色查表复合修复（二者贡献未单独分离），R5 同机位三区（FFmpeg RGB24 + `0.299/0.587/0.114` 大框）绝对差 `0.543–0.942` 个 8-bit 码值；② R2 确认小椭圆硬裁大圆渐变在右侧葱姜产生清晰斜界 | 色彩标签/查表与解码路径未统一；Canvas 径向渐变半径超出裁切椭圆 | **Step 4 色彩管理与渐变绘制规范**：抽帧入浏览器须显式转换色彩并剥离 `gAMA`/`cHRM`/`cICP`；同机位接缝选定单一亮度矩阵核算（8-bit `< 1.0` 码值）；渐变在缩放坐标系完整衰减至 `alpha=0`。 |
| S6 | **AI 机械序失控 vs 本地合成双盖与掌根遮罩漏边**（`REVIEW-V3-FINAL.md` / `R2` / `R3` / `R4` / `R5`）：① AI 原片/重拍阶段出现提盖穿帽、灰穿底盘、退手单帧跳切；② R3/R4 **本地分层合成**阶段出现双盖与右掌根遮罩漏边（R4 下移 20px 露出空景，R5 仍见小鱼际至腕侧漏边），绝不将本地合成双盖归因 AI 生成 | 刚性机械序硬靠 AI 生成；本地遮罩返修仅补单点未核查整段外轮廓 | **Step 3 两轮止损 + Step 4 遮罩整廓三图复核**：刚性机械序两轮失手即转 0 积分本地分层合成；遮罩必须用「源帧 vs 成品 vs 空景」三图对齐检查整段外轮廓与移动包络。 |
| S7 | **三层无损核验与审核裁定/用户豁免分列**（`REVIEW-V3-FINAL.md` 至 `REVIEW-V3-FINAL-R5.md`）：终审迭代至 R5，三层一致性（`YUV420P MD5` / `RGB24 MD5` / `H.264 VCL NAL`）均 `1632/1632` 相等，R5 独立结论仍为打回；项目经理呈报实片与 R5 报告后，主人明确拍板「豁免两处微瑕，验收 v3.0 成片并定稿 Skill v1.0」（安装另待审批） | 缺少载荷级无损校验；须区分独立审核铁线与主人止损豁免权 | **Step 5 三层无损核验 + 止损豁免边界**：强制三层 100% 相等；审核绝不私降门槛，收益递减时由主人原速审看拍板，审核裁定与用户豁免记录分列归档。 |

---

## 二、通用确定性核验命令速查

执行可复用 §2.1 做基础冒烟、§2.3 做制作抽帧。§2.2 三层全检、§2.4 接缝量测、§2.5 实片复核与完播均由专职审核完成。下列 `1632` 帧和 `512` 步长仅为示例，按实际时间轴和时基传参。

### 2.1 封装、色彩元数据、`PTS` 等距（JSON 防 SEI 干扰）与 `moov` 前置

```sh
# 1. 检查分辨率、像素格式、帧率、色彩范围/矩阵/传递/原色与音轨数
ffprobe -v error -count_frames -show_streams \
  -show_entries 'stream=codec_name,codec_type,width,height,pix_fmt,color_range,color_space,color_transfer,color_primaries,r_frame_rate,avg_frame_rate,time_base,duration,nb_read_frames' \
  -of json "$MASTER"

# 2. 用 JSON 提取 frames[].pts（避免首帧 SEI side_data 污染 CSV），显式传入预期总帧数与预期步长并严格断言
# 示例：EXPECTED_FRAMES=1632 EXPECTED_STEP=512
ffprobe -v error -select_streams v:0 -show_frames -show_entries frame=pts -of json "$MASTER" \
  | python3 -c "
import json, sys
expected_frames, expected_step = int(sys.argv[1]), int(sys.argv[2])
frames = json.load(sys.stdin).get('frames', [])
assert frames, 'no video frames decoded'
pts = [int(f['pts']) for f in frames]
deltas = sorted(set(b - a for a, b in zip(pts, pts[1:])))
print(f'frames={len(pts)} pts0={pts[0]} deltas={deltas}')
assert len(pts) == expected_frames, f'frame count mismatch: got {len(pts)}, expected {expected_frames}'
assert pts[0] == 0, f'first PTS != 0: {pts[0]}'
assert all(b - a == expected_step for a, b in zip(pts, pts[1:])), f'step mismatch: got {deltas}, expected [{expected_step}]'
" "$EXPECTED_FRAMES" "$EXPECTED_STEP"

# 3. 检查顶层 atom 顺序（moov 须位于 mdat 之前）
python3 -c "
import struct, sys
with open(sys.argv[1], 'rb') as f:
    pos = 0
    while True:
        hdr = f.read(8)
        if len(hdr) < 8: break
        size, kind = struct.unpack('>I4s', hdr)
        print(kind.decode('latin1'), 'offset=', pos, 'size=', size)
        if size == 1: size = struct.unpack('>Q', f.read(8))[0]
        elif size == 0: break
        pos += size; f.seek(pos)
" "$MASTER"
```

### 2.2 三层无损一致性（YUV420P / RGB24 `framemd5` + H.264/MP4 VCL NAL 全量比对）

> **VCL NAL 比对适用前提**：本技能交付的标准 H.264/MP4（`avc1`/`avc3`，每视频包对应 1 个访问单元）。脚本直接解析 MP4 `avcC` 声明的 NAL 长度字段字节数，校验每包内 NAL 边界，按序对类型 `1–5` 负载（带长度前缀）逐访问单元求完整 64 位 SHA-256；母版与分段串联有任何 1 帧差异即报告总差异数与首个零基索引并失败退出。

```python
#!/usr/bin/env python3
"""用法: python3 verify_lossless_3layer.py <master.mp4> <seg1.mp4> [seg2.mp4 ...]"""
import hashlib, struct, subprocess, sys

def get_framemd5(path, pix_fmt):
    out = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-xerror", "-i", path, "-map", "0:v:0",
         "-pix_fmt", pix_fmt, "-f", "framemd5", "-"], text=True
    )
    hashes = [ln.split(",")[-1].strip() for ln in out.splitlines() if ln and not ln.startswith("#")]
    assert hashes, f"no framemd5 lines for {path}"
    return hashes

def _iter_boxes(buf, start, end):
    pos = start
    while pos + 8 <= end:
        size, kind = struct.unpack(">I4s", buf[pos:pos+8])
        hdr = 8
        if size == 1:
            size = struct.unpack(">Q", buf[pos+8:pos+16])[0]; hdr = 16
        elif size == 0:
            size = end - pos
        yield kind, pos + hdr, pos + size
        pos += size

def get_mp4_vcl_hashes(path):
    with open(path, "rb") as f:
        data = f.read()
    moov = next(( (s, e) for k, s, e in _iter_boxes(data, 0, len(data)) if k == b"moov" ), None)
    assert moov, f"missing moov in {path}"
    for k, s, e in _iter_boxes(data, *moov):
        if k != b"trak": continue
        mdia = next(( (ms, me) for mk, ms, me in _iter_boxes(data, s, e) if mk == b"mdia" ), None)
        if not mdia: continue
        hdlr = next(( (hs, he) for hk, hs, he in _iter_boxes(data, *mdia) if hk == b"hdlr" ), None)
        if not hdlr or data[hdlr[0]+8:hdlr[0]+12] != b"vide": continue
        minf = next(( (is_, ie) for ik, is_, ie in _iter_boxes(data, *mdia) if ik == b"minf" ))
        stbl = next(( (bs, be) for bk, bs, be in _iter_boxes(data, *minf) if bk == b"stbl" ))
        st = {bk: (bs, be) for bk, bs, be in _iter_boxes(data, *stbl)}
        # 解析 avcC 获取 NAL 长度前缀字节数
        sd_s, sd_e = st[b"stsd"]
        ent_s, ent_e = next(( (es, ee) for ek, es, ee in _iter_boxes(data, sd_s + 8, sd_e) if ek in (b"avc1", b"avc3") ))
        avcc_s, _ = next(( (cs, ce) for ck, cs, ce in _iter_boxes(data, ent_s + 78, ent_e) if ck == b"avcC" ))
        nal_len_size = (data[avcc_s + 4] & 0x03) + 1
        assert 1 <= nal_len_size <= 4
        # 解析 stsz / stsc / stco(co64)
        sz_s, _ = st[b"stsz"]
        fixed_sz, sample_cnt = struct.unpack(">II", data[sz_s+4:sz_s+12])
        sizes = [fixed_sz] * sample_cnt if fixed_sz else list(struct.unpack(f">{sample_cnt}I", data[sz_s+12:sz_s+12+4*sample_cnt]))
        sc_s, _ = st[b"stsc"]
        sc_cnt = struct.unpack(">I", data[sc_s+4:sc_s+8])[0]
        sc_entries = [struct.unpack(">III", data[sc_s+8+i*12:sc_s+20+i*12]) for i in range(sc_cnt)]
        if b"stco" in st:
            co_s, _ = st[b"stco"]
            co_cnt = struct.unpack(">I", data[co_s+4:co_s+8])[0]
            chunks = list(struct.unpack(f">{co_cnt}I", data[co_s+8:co_s+8+4*co_cnt]))
        else:
            co_s, _ = st[b"co64"]
            co_cnt = struct.unpack(">I", data[co_s+4:co_s+8])[0]
            chunks = list(struct.unpack(f">{co_cnt}Q", data[co_s+8:co_s+8+8*co_cnt]))
        au_hashes, idx = [], 0
        for ci, chunk_off in enumerate(chunks, 1):
            spc = next(e[1] for j, e in enumerate(sc_entries) if e[0] <= ci and (j+1 == len(sc_entries) or ci < sc_entries[j+1][0]))
            off = chunk_off
            for _ in range(spc):
                if idx >= sample_cnt: break
                pkt = data[off:off+sizes[idx]]; off += sizes[idx]; idx += 1
                pos, vcl_parts = 0, []
                while pos < len(pkt):
                    assert pos + nal_len_size <= len(pkt), f"truncated NAL length at AU {len(au_hashes)}"
                    nlen = int.from_bytes(pkt[pos:pos+nal_len_size], "big")
                    assert nlen > 0 and pos + nal_len_size + nlen <= len(pkt), f"NAL out of bounds at AU {len(au_hashes)}"
                    nal_type = pkt[pos + nal_len_size] & 0x1f
                    if 1 <= nal_type <= 5:
                        vcl_parts.append(pkt[pos:pos + nal_len_size + nlen])
                    pos += nal_len_size + nlen
                assert pos == len(pkt) and vcl_parts, f"invalid AU boundary or empty VCL at AU {len(au_hashes)}"
                au_hashes.append(hashlib.sha256(b"".join(vcl_parts)).hexdigest())
        return au_hashes
    raise RuntimeError(f"no video track in {path}")

def compare(label, m_list, s_list, check_dup=False):
    if len(m_list) != len(s_list):
        print(f"[FAIL] {label}: len mismatch master={len(m_list)} segs={len(s_list)}"); sys.exit(1)
    diffs = [i for i, (a, b) in enumerate(zip(m_list, s_list)) if a != b]
    if diffs:
        print(f"[FAIL] {label}: {len(diffs)} mismatches, first_diff_idx={diffs[0]}"); sys.exit(1)
    if check_dup:
        dups = sum(1 for a, b in zip(m_list, m_list[1:]) if a == b)
        if dups != 0:
            print(f"[FAIL] {label}: adjacent duplicate pairs={dups}"); sys.exit(1)
        print(f"[PASS] {label}: {len(m_list)}/{len(s_list)} exact match, adjacent_dups=0")
    else:
        print(f"[PASS] {label}: {len(m_list)}/{len(s_list)} exact match")

master, segs = sys.argv[1], sys.argv[2:]
for pix in ("yuv420p", "rgb24"):
    compare(f"framemd5:{pix}", get_framemd5(master, pix), [h for s in segs for h in get_framemd5(s, pix)], check_dup=True)
compare("h264_vcl_nal", get_mp4_vcl_hashes(master), [h for s in segs for h in get_mp4_vcl_hashes(s)])
```

### 2.3 自动宽高抽帧并剥离 PNG `gAMA`/`cHRM`/`cICP`（适配 1080p / 720p 任意分辨率）

> **色彩转换说明**：下面命令按输入流 `bt709` 有限范围（`tv`）显式转至全范围（`pc`）`rgb24`，再由 Pillow 写出仅含 `IHDR/IDAT/IEND` 的无标签 PNG。浏览器通常将无标签 PNG 按 sRGB 解释；**剥离色彩块本身不等同于完成正确色彩转换**，须确保编码、抽帧与 Canvas 合成采用一致的输入矩阵和范围。

```python
import json, subprocess, sys
from PIL import Image

def extract_clean_rgb_png(clip, frame_idx, out_png, in_matrix="bt709", in_range="tv"):
    probe = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height", "-of", "json", clip], text=True
    ))
    stream = probe["streams"][0]
    w, h = int(stream["width"]), int(stream["height"])
    vf = f"select=eq(n\\,{frame_idx}),scale=in_color_matrix={in_matrix}:in_range={in_range}:out_range=pc"
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", clip, "-vf", vf,
         "-frames:v", "1", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    )
    expected = w * h * 3
    if len(raw) != expected:
        raise ValueError(f"Frame {frame_idx} out of range or truncated: got {len(raw)} B, expected {expected} B ({w}x{h})")
    Image.frombytes("RGB", (w, h), raw).save(out_png, format="PNG")
    return w, h
```

### 2.4 同机位跨幕接缝三区亮度差核验（自动宽高 + 双口径明确区分）

**换画幅或机位先换采样框**。下方 `rois` 是 1920×1080 横版示例，读取宽高不会重排采样框。竖版按实景重新冻结同机位静区，逐框确认 `0 ≤ x0 < x1 ≤ 宽`、`0 ≤ y0 < y1 ≤ 高`。空框、越界或非有限均值一律判为无效，修正后重测。

> **口径与量纲说明**：
> - **8-bit 标度**（满量程 `255`）比较阈值应写作 **`< 1.0` 个码值**；归一化至 `[0, 1]` 标度后才写作 **`< 1/255`**；
> - 通用规范要求审核前**选定单一亮度矩阵或原始 Y 平面**并匹配阈值。以《老北京铜锅涮羊肉》R5 母版 `F971→972` 同一 FFmpeg RGB24 解码路径为例：
>   - 采用 R5 历史灰度公式（`0.299R + 0.587G + 0.114B`）：左下木面 `0.691`、后窗 `0.942`、托盘 `0.543`（三区均 `< 1.0` 个码值）；
>   - 若改用 BT.709 权重（`0.2126R + 0.7152G + 0.0722B`）：三区依次为 `0.765`、`1.059`、`0.556`（后窗跨过 `1.0`）。

```python
#!/usr/bin/env python3
"""用法: python3 verify_seam_luma.py <master.mp4> <prev_idx> <next_idx> <rec601|bt709> [threshold]"""
import json, subprocess, sys, numpy as np

WEIGHTS = {"rec601": (0.299, 0.587, 0.114), "bt709": (0.2126, 0.7152, 0.0722)}

def read_rgb_frame(path, frame_idx):
    probe = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height", "-of", "json", path], text=True
    ))
    w, h = int(probe["streams"][0]["width"]), int(probe["streams"][0]["height"])
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", path, "-vf", f"select=eq(n\\,{frame_idx})",
         "-frames:v", "1", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    )
    if len(raw) != w * h * 3:
        raise ValueError(f"Frame {frame_idx} empty or out of range: {len(raw)} != {w*h*3}")
    return np.frombuffer(raw, np.uint8).reshape(h, w, 3).astype(np.float64)

def luma_mean(img, box, weights):
    x0, y0, x1, y1 = box
    p = img[y0:y1, x0:x1]
    return float((weights[0]*p[...,0] + weights[1]*p[...,1] + weights[2]*p[...,2]).mean())

if __name__ == "__main__":
    master, prev_idx, next_idx, mode = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    thresh = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
    w = WEIGHTS[mode]
    f_prev, f_next = read_rgb_frame(master, prev_idx), read_rgb_frame(master, next_idx)
    rois = {"wood": (80, 880, 400, 1050), "window": (100, 40, 500, 220), "tray": (1180, 750, 1280, 810)}
    failed = []
    for name, box in rois.items():
        diff = abs(luma_mean(f_prev, box, w) - luma_mean(f_next, box, w))
        print(f"{mode} {name}: {diff:.3f}")
        if diff >= thresh:
            failed.append(f"{name}={diff:.3f}>={thresh}")
    if failed:
        print(f"[FAIL] {mode} luma jump exceeded threshold: {', '.join(failed)}")
        sys.exit(1)
    print(f"[PASS] {mode} all ROIs < {thresh}")
```

### 2.5 全文本满亮读速核算、遮罩整廓复核与无声/有声原速播放

- **有效字计数与读速公式**（与主文完全统一）：
  - 仅计中文汉字（正则 `[\u4e00-\u9fff]`），剔除序号、标点、阿拉伯数字与英文单位；
  - 示例：`「实际食用须彻底煮熟（中心温度 ≥70℃）」` → 剔除括号、`≥`、`70`、`℃` 后计 **13 个有效汉字**；若在 `24 fps` 下连续满亮 `32` 帧，实测读速 `13 / (32 / 24) = 9.75 汉字/秒 ≤ 12.0`。
- **遮罩整廓三图核验**：将「源帧（按平移量对位）、成品实帧、同机位空景」并排取原尺寸裁区，沿目标完整外轮廓采样比对 `7×7` 像素均值，确认目标本体匹配源帧且无空景像素渗入。
- **本地 1× 原速完整播放（无声交付 vs 有声交付）**：
  横版示例窗口为 `960×540`，竖版将两条播放命令的窗口改为 `-x 405 -y 720`，另以原尺寸复核关键裁区。
  ```sh
  # 无声纯视觉交付（-an 关闭音轨）
  ffplay -hide_banner -stats -an -noframedrop -autoexit -x 960 -y 540 "$MASTER"

  # 有声交付（保留音轨 1× 原速完播，核查口播/环境声/配乐混音与音画同步）
  ffplay -hide_banner -stats -noframedrop -autoexit -x 960 -y 540 "$MASTER"
  # 同步核对音视频流时长差（应接近 0s）
  ffprobe -v error -show_entries stream=codec_type,codec_name,sample_rate,channels,duration -of json "$MASTER"
  ```

---

## 三、原生 9:16 专项复查与本地修复

沿用主文 Step 2 五分区。下列数字取自铜锅涮羊肉竖版 v3.1，用于复现问题。具体镜号、帧数、字体和预算不跨项目照搬。括号内为方案或审核轮次。

### 3.1 重做构图先看图（方案复检、门禁二、v3.1 门禁二 R2）

**铜锅围炉模板**。采用这套构图时，图谱沿紧凑椭圆环排，中景锅宽占画宽 `55%–60%`（`594–648px`），显著大于配盘与蘸料碗。特写后锅宽为前盘宽 `1.0–1.25×`，锅顶及附件退至顶栏下方。下列实测值仅对应本例。其他布局仍须逐对检查引线、主体包络、净空和碰撞，按本片批准的比例复核。

1. **图谱收紧**。复用横版素材时，先从锚点坐标扣除旧画布的平移量，再对主体、锚点和解剖窗做同一变换，用无窗叠点图确认部位。椭圆盘心取 `(cx + Rx·cos θ, cy + Ry·sin θ)`，按锚点方位匹配盘位。本例中心 `(540,852)`、半轴 `356/320px`、12 盘每隔 `30°` 排布，外签上五下七。可顺弧轻叠吻颊外缘，眼、锚点与文字须清晰。连线逐对检查 `n(n−1)/2` 对，12 条即 66 对，零交叉且不碰邻盘或标签。弹盘直径 `340px`，含辉光按 `380px` 外框检查。
2. **按景别量锅盘比例**。中景取锅耳等实体最外沿，排除阴影和空白。设计占宽 `612/1080 ≈ 56.67%`，实图约 `611px`，两侧盘约 `245px`，主锅明显更大。立盘特写分别量首尾，后锅宽 `642px`，前盘宽 `610/592px`，比值约 `1.05×/1.08×`。锅帽不能碰章签，腕袖应自然从侧边退出。即便没压字，伸入底部避让区仍打回。
3. **按实物检查整条轨迹**。叠加五区线，查弹出、脉冲、微浮、飞离和落定回弹。审核逐帧对照外接框和实体轮廓，逐件查锅口、桌沿、肉盘、筷尖、筷架及已落位碗碟，碰撞为 0。本例蘸料用 `alpha > 160/255` 分离实体与投影，不能拿这个阈值验文字。初审第二组虽避开锅框，仍在预演 F125 盖住筷尖。
4. **0 视频积分看图**。并排比较受影响的新旧构图。本例对照板列出图谱、空桌、摆盘、终宴及特写首尾，标实测锅宽、盘宽、比例和安全线。另交实际文字叠图与 24fps 预演。专职审核先复核，主人再看板看片确认比例。两项均通过才按授权逐镜重拍。静帧和拆层仍按各自台账核算，沿用已过审的未变镜头。

### 3.2 字幕按实字验收（门禁二 R2/R3、门禁四及 R2）

- 常规单行先用 `34px`，超宽改 `31px`，仍超宽就缩文并重算读速。本例每条至多 16 个有效汉字。实际排版要计入标点、数字、单位与阴影。
- 上行动作签切换，下行食安轨固定基线跨缝。两行绘制前各自显式设 `ctx.textBaseline = 'alphabetic'`，禁用 `middle`。本例霞鹜文楷字重 600，上行 `24px` 基线 `1447`，下行 `22px` 基线 `1480`，描边宽 `3px`、柔影模糊 `2px`、下移 `1px`。误用 `middle` 曾使下行延至 `1495`，越界 6 行。
- **净空**。以真实字体、文案和合成参数，在未裁切的透明层上分行扫描 `alpha > 0`（包括描边和柔影）。每种上行都要和下行配对测。设两行像素纵界为闭区间 `[a,b]`、`[c,d]`，则上、行间、下净空分别为 `a−1420`、`c−b−1`、`1489−d`，三者都须大于 0。空白缺字、裁边或压主体均失败。

| 实际动作签 | 上行像素行 | 下行食安像素行 | 上 / 间 / 下净空 |
| --- | --- | --- | --- |
| 沸汤轻涮（时间压缩示意） | 1424–1454 | 1459–1487 | 4 / 4 / 2 px |
| 提起沥汤｜灰白微卷无红丝 | 1422–1455 | 1459–1487 | 2 / 3 / 2 px |

- **亮度与读速**。在解码成片上核对实际满亮字芯和同位置背景，按线性化 sRGB 相对亮度算 `(L亮+0.05)/(L暗+0.05)`，最低 `≥ 4.5:1`。字芯可用纯填字蒙版 `alpha ≥ 242/255` 定位，净空仍查全非零像素。下行独立轨覆盖 `48+49=97` 帧，整轨首尾各淡变 4 帧，食安轨 F1324–1412 连续满亮 89 帧，F1367→1368 保持 `alpha=1.0`，13 字读速 `13×24/89 ≈ 3.51` 字/秒。
- **开场层级**。从下到上依次绘制底图和主体、F0–F5 渐显暗层、顶栏和底签。若暗层盖字，F4 字芯仍暗，首章签和首底签各少 1 个满亮帧。复核 F4 与 F5 字芯及整轨，本例修后分别满亮 676 帧和 64 帧。

### 3.3 去平盘参考链与重拍计次（门禁二 R2、v3.1 方案及门禁二 R2）

- **去平盘参考链**。约 60° 立盘等大角度转姿，生成尾帧的 `i2i` 禁止喂入平放首帧或含该姿态的衍生图。只引用同机位空桌背景和独立食材素材，依赖单向无环。此限制仅针对生成尾帧，后续动作可用合格首尾双帧。看外壁、底弧、双手握点和随盘转动，单张斜图不能证明准确角度或全程零滑落。
- **计次键**。`run_veo` 提交前必须按实际输入文件计算并校验 `(镜号, 首帧 SHA-256, 尾帧 SHA-256)`，两项散列均用完整 64 位，单首帧模式尾项固定为 `null`。跨首轮和返工账合并同键记录，同因连续两轮失败立即停止自动重试，转本地 0 积分合成。禁止只看镜号，也禁止靠改名、重编码或微调绕过止损。仅获批且更换关键帧的新构图按新键另计，其他变更沿用原计次，保留旧键、失败原因与全部实耗。
- **不重置预算**。调用前锁定看图通过的文件散列，核销上一笔，实时查余额，串行单次提交。程序硬限取本镜核准额、可用余额、分账剩余额和总预算扣除已用及在途预占后余额的最小值。报价超限即停。构图另计次数不增加总额，也不重开已转本地的镜头。

### 3.4 本地 0 积分修复与复检（门禁三、门禁四、v3.1 门禁二及终审 R2）

| 风险 | 执行的局部修复 | 专职审核的复检条件 |
| --- | --- | --- |
| 盖帽一起升、双帽、粒子穿壁 | 锁机位、烟囱与帽轴。分层提起单只环盖，完全越过闭帽后同一帽片绕原轴旋开，再揭示剖视。合拢时按实体遮挡收掉粒子 | 帽轴无漂移，盖帽无伸缩、脱轴或穿插，盖顶不越栏，汤环密封、炉箅有承托、灰止于盘，闭壁前不残留气流 |
| 手碰锅耳却没有落座 | 托盘固定，双手执耳带锅体垂直下降，触盘、稳住再连续退手 | 以落定帧对位，托盘不动，锅体确有向下位移并在接触处停止。本例纵偏移从 `−56px` 到 `0`，无双锅、双盘或跳手 |
| 右沿指尖、亮矩形、撤罩闪跳 | 入汤和提起分别净边。跟踪筷缘和指影，用同机位木纹补底，逐行对邻域做亮度校准，边缘宽羽化并平滑撤罩，保护双筷与筷间空隙 | 查源帧、成品、空景的整段包络，连同启撤前后帧及下一镜。净边片、母版、交付版均无残指、直边亮块、断筷、双边或跳闪。疑似残点先对齐移动筷缘再判 |
| 双关键帧盘纹或肉褶硬跳 | 锁定同一盘面纹理，以盘沿和握点跟踪透视变化，将同盘纹理投影回运动盘面，保留手指遮挡和盘壁显露 | 盘纹、肉片与盘沿一起转动，无突然换盘、肉片滑移或透手。跨镜还要放大看纹理，亮度均值合格仍可能跳变 |
| 局部修色、修帽误盖邻物 | 从修前图出发，只在目标遮罩内合成。严禁整块替换含其他器物的行段，更新核验板和实际输入散列 | 无损图差分限于授权区，保护区逐像素不变。曾因替换顶部 614 行抹掉两组蘸料。复检八组同位，保留蘸痕、油涡和投影 |

### 3.5 动作压短只映射一次（方案 R3、门禁三、终审 R2）

1. **先定动作端点**。门禁二用关键帧区分悬肉、浸没、沥汤三态。门禁三试拍入汤，只与已有浸没目标图对齐，查实际采用末帧的泡纹、反光或折射是否连续越过上折脊、前褶和筷尖。肉色和像素均差不能证明覆水或熟度。下一镜完成后再验两镜实帧。
2. **保首尾单调取帧**。可用源区间长 `N`，采用 `M` 帧，`2 ≤ M ≤ N`。从零编号，`k=0..M−1`，取 `round(k*(N-1)/(M-1))`，区间非零起点再加偏移。索引严格递增，将实际索引、源片散列、分段帧与全局帧写入 `timeline_manifest.json`。本例 72→48，`round(k*71/47)` 得到 48 个不同索引，步长 1 或 2。采用 F47 对应源 F71、全局 F1367，直接截到源 F47 会露肉。
3. **接入净边片**。下一镜先去共享首帧，再选定 49 帧。已经去重、映射和净边的两片分别顺取 `0..47`、`0..48`，禁止再套源索引或再次去首帧。核对接入文件的散列和跨缝实帧，F1367→1368 均全浸没，水线和筷尖连贯，无重复、倒退、断亮，尾段仍有滴汤。

### 3.6 执行与审核分工红线（双画幅通用）

- **执行**只做快速制作和基础冒烟核验。核封装、帧数、PTS，有声版查响度与峰值，快速目检关键动作和剪点，交实际文件的完整 SHA-256、制作中已有的帧映射和台账。严禁编写大套冗余全量逐帧像素自检脚本，审核不得要求执行重复全检。
- **专职审核**按冻结散列核实对象，独立做深层逐帧复核、整廓三图、碰撞、像素净空、满亮与对比度验收。分段串联对无水印母版做 YUV420P、RGB24、VCL NAL 三层全量一致性检查，水印配乐派生版单独查双侧避让、音画同步、响度和 1× 完播。水印遇遮挡动态淡出并恢复，左章签仍须独立避开主体。打回逐项给出版本、帧号、区域、实测偏差与复检条件。
- **终审实例**。四段 `684+288+276+384=1632` 帧，24fps 共 68 秒，时基 `1/12288`，PTS 从 0 恒增 512。三层各 `1632/1632` 相符，相邻重复 0。实际交付字芯最低对比度 `10.27:1`，带音轨复播至队列清空、丢帧 0。门禁四初审时三层已经全等，动作和文字缺陷仍导致打回。修复后经 R2 复检通过。

## 四、逐镜工序、动态复检和调用对账（双画幅通用）

### 4.1 直接填写原六列逐镜表

按[创作指南第 4 节](step1-5-creative.md)从每行生成对应镜号的实际提示词或动作说明。动作方向、接触反馈或终态变化时同步更新输入与前后镜，沿用第 3.3 节计次，不因改词重置。按[互动指南](audience-memory.md)将辨认对象和可见区间记入验收判据，不增加列。

为同一批食材、器皿、锅盖和工具取稳定编号。适用时记食材形态、份量与位置，锅口朝向和盖位，灶火、汤面高度与流动，工具受力点、手势进出和遮挡。下表是 24 fps 的演示镜头，帧号用于说明连续性，不代表真实烹调时长。

| 镜号与全局帧 | 动作前 | 工具方向与接触过程 | 动作后可见结果 | 跨镜共用细节 | 验收判据 |
| --- | --- | --- | --- | --- | --- |
| S04 [96,144) | 锅 A 开盖，汤面微动，碗 B 有料 C | B 从右上靠近，F112 倾斜，F120 首粒入汤，F134 末粒离碗 | B 空，C 已入锅，涟漪扩散 | 盖在左，火力未变，勺在右侧 | 料离碗后才入汤，汤面反馈随接触出现，出入量相符 |
| S05 [144,192) | 延续锅 A、料 C、涟漪，空 B 退出 | 勺从右侧入汤接触 C，顺向带起液体 | C 随液体移动，勺抬起后有回落 | 同一锅沿和台面，盖未归位 | F143→144 不重放落料，勺沿不穿锅，锅内无重复食材 |

- 对照前镜末帧和后镜首帧。连续动作还要检查速度方向和遮挡关系。机位变换按实物方位核对，不能只认画面左右。跳时、换锅、分批、补水、调火须在分镜交代，继承至下一镜。
- 修改一道工序时沿关联镜号向后核查，直到食材、器具与时间轴均重新对齐。仅有变色或沸腾画面不能证明食安结论。食安依据按 Step 1 单列，食安轨跨镜保持满亮。

### 4.2 在原审核表补动作证据

| 镜号 / 版本 / 画幅 | 目标区域与实体 | 预期动作、起动 / 极值 / 接触 / 落定帧 | 实际轨迹与偏差 | 证据帧 / 缺陷等级 / 复检区间 |
| --- | --- | --- | --- | --- |

- 真实事件按发生顺序记帧，未发生的状态标为不适用。执行者交已有抽帧、映射和摘要。专职审核复看短动作全轨迹、相邻帧和接点，按第 2.4、2.5 节取证。原速听看与逐帧验收各做一次，返修按影响复检，保留终版完整验收。
- 互动镜头按画幅核对所问细节、观众看清的区间和问题出现的时刻。按实际满亮帧复算新增文字，核查是否挤压食安轨、关键拟音或遮住落料。冲突时先取消片内追问，保留事实、动作和安全提示。
- 夹取查夹持先后与滑落，倾倒查离开容器、连续落点和液面反馈，开盖查净空与遮挡，锅内循环查主体纹理、沸泡生灭和液面流向。对比含实体的局部区域和固定背景。全画面的帧差不能代替实体运动检查。
- 短片裁尾、变速或重构图后，按最终 `timeline_manifest.json` 回查唯一源帧，重新核算相关文字的满亮帧、接触时刻与净空。评级和问题记录采用[公共分级](video-production/review-protocol.md)，三层全检与用户豁免规则按主文 Step 5 执行。

### 4.3 在四本原账内关联试拍、实耗和返工

每次调用记录所属分账、画幅、镜号、授权范围、输入摘要、计次键、请求号、服务端任务号、预占、实扣、退款凭据、可用余额和产物。涉及重拍沿用第 3.3 节的计次键与两轮止损。预先编号便于追踪，不能靠改名重置尝试。

- 提交前按原预算校验并预占。服务端已有任务号先查原单，状态不明保持预占，不能推定失败未扣费；同一回执只核销一次。按实际结算更新余额，退款以到账为准。返工缓冲与实际消耗关联同一笔，不跨账重复计入总支出，单位不同不相加。
- 门禁三报告首个高难镜的输入、实际效果、实扣、在途预占与余量，再依原许可决定是否扩大制作。改为确定性合成后保留历史消耗和失败原因，按第 3.6 节分工复查，不额外启动付费重拍。

## 双幅总装与分发

在片目录运行，S 指向本技能的 scripts。双机位命令如下，旧片只在原项目中运行 `compose.py --chunk C01` 或显式 `compose.py --master vN --aspect 16:9`（竖版传 9:16）。保留原人工终审、三层一致性检查和双机位独立机检。

```sh
python3 -B "$S/cooking_matrix.py" init
# 分机位冻结、预演、复核后总装
python3 -B "$S/compose.py" --master v1
# 终审通过且封面文案定稿后，在两机位共同的父目录打包
python3 -B "$S/cooking_matrix.py" pack
```

- `9x16/` 与 `16x9/` 各自登记 design-tokens.json、render-manifest.json 和 timeline_manifest.json。按公共模板填写 subtitle.font（片内字体路径）、colors.subtitle、colors.outline。各段 depends 至少绑定设计、时间轴、字体、原生 RGB PNG 底图或逐帧序列及使用的动效。混音母带可用时间轴 audio 指定并冻结，省略即无音轨。
- 两幅 shots 的 id 与全局起止帧一致，独立填写 base 或 frames、动效和可选 guard_frame（本镜有内容的帧，默认中帧）。公共 aspect_guard.check_wide 逐镜检查横母版及水印版，和竖母版同帧排查拉伸。即使在 16x9 目录单独用 `compose.py --master vN --aspect 16:9`，也必须先通过同版 9x16 母版机检。自动核对竖母版摘要、镜号和起止帧，打包时再查横母版与水印版的逐镜 `wide` 比对记录。只有独立目录用 `cooking_matrix.py init --aspect 16:9` 立项且没有配对竖版的项目可免对照，旧单横版须按立项记录在 render-manifest.json 明确 `"aspect":"16:9"`。
- 时间轴可附下列字段。按实际锅沿、手、筷勺的运动包络列 occlusions，每项为起帧、止帧、包络。水印区相交时自动隐藏，额外人工避让用 hide。各帧区间左闭右开。上下行分别铺满指定区间，跨镜常亮食安提示只写一次。印前检查字色和描边，编码后仍须核实实笔画对比度、动作、食安提示及所有遮挡极值。

```json
{"brand":{"watermark":"核准署名","hide":[[10,16]]},
 "occlusions":[[36,54,[1450,70,1500,122]]],
 "subtitle":[{"start":0,"end":48,"text":"切片"}],
 "safety":[{"start":0,"end":96,"text":"另核中心温度"}]}
```

- 每机位在 output/vN 保留 clean.mp4、烹饪-画幅-水印版.mp4、qc.json，按报告 watermark_video.file 与 sha256 锁定上传文件。双幅预算按静帧、拆层、视频积分、返工四账分别核列 ×2、核实余额，不因本机合成产生付费授权。
- 按[多端接口](video-production/matrix.md)准备 matrix.json。xhs-cards 按已审事实做食材部位、火候、配比和食安备忘 6–12 张图。客观中心温度及依据单列，变色、参考时长和个人偏好均不得充当食安标准。youtube-pack 仅用 `16x9/output/vN/烹饪-16x9-水印版.mp4` 和同目录 qc.json，配同版 1920×1080 原底与封面，避开右下时长标。标题、简介、章节中英双语，00:00 起按全局帧号整除 24 换算，逐项填馆藏、CC BY、配乐署名及 AI 合成声明。短片按公共规则可省章节。
- 默认不读 article，不写 WECHAT_ARTICLE。明确要求长文才执行 `pack --include-cooking`，仅用已核准 voiceover，另获微信草稿授权才再加 --draft。三平台草稿和合集注册见 [Step 6.5 与 Step 7](../SKILL.md#step-7-三平台草稿箱)。

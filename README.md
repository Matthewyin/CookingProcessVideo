# cooking-process-video

烹饪过程视频制作 Skill，当前版本 **1.4**。适用于菜品工序、食材解构、地域吃法、技法与炊具原理。支持 16:9 横屏和原生 9:16 竖屏，均为 24 fps。

[可选离线动效 1.0](skills/cooking-process-video/references/video-production/motion.md) 支持多轨定时、路径运动、轮廓渐绘、局部聚焦、跟随标注、遮罩与逐帧缓存。制备端需自备 GSAP 3.15.0 和两项插件，设置 `GSAP_DIST` 并指定或自动查找 Chrome。无动效项目与冻结后的合成端无需浏览器和 GSAP。

[新片制作补充流程](skills/cooking-process-video/references/video-production/reel.md)包含案例对照、代表镜定调、分镜板与动态预演、检索复盘、同版双审核对、节拍建议、资产复用、混音与无声预演、首尾帧输入规划及多画幅封面。仅供新立项完整制作。首尾帧、真实服务和双审派发均未联调。

## 安装

```bash
npx -y skills add Matthewyin/CookingProcessVideo -g --skill cooking-process-video
```

手动安装时请完整复制 [cooking-process-video](skills/cooking-process-video) 目录，保留随包的公共规范、模板和项目检查工具。

## 试用

> 用 $cooking-process-video 策划一期老北京炸酱面，给我三种不同讲法。每种写出前三秒、关键动作和一个能让观众聊起自家菜码的问题。先只做策划。

> 用 $cooking-process-video 检查铜锅涮肉的竖屏分镜。找出动作衔接、文字读速和食安提示的冲突，给出调整建议和置顶评论草稿。

## 制作流程

- [主入口](skills/cooking-process-video/SKILL.md)规定考证、试拍、分段组装、终审和发布包的交付顺序。
- [创作指南](skills/cooking-process-video/references/step1-5-creative.md)从六种讲法中比较三套方案和三档深度，把食材状态、接触过程、拟音与镜头提示词关联起来。
- [餐桌记忆与互动](skills/cooking-process-video/references/audience-memory.md)从家常经历、实物辨认和地方差异设计自然提问，结合真实反馈找下一期选题。无字版保留画面表达，置顶评论只交草稿。
- [实战复查表](skills/cooking-process-video/references/case-checklist-and-pitfalls.md)以炸酱面和铜锅涮肉为例，核对动作、读速、构图和母版一致性。
- [公共规范](skills/cooking-process-video/references/video-production/README.md)提供项目初始化与输入检查，横竖版分别建立项目目录。

仅做策划或复盘无需启动视频生成。实际制作按选定方案准备 Python 3、FFmpeg / FFprobe、浏览器、素材与可用的制作服务。仓库未附字体、账号凭据、项目原片或第三方模型。付费生成与对外发布需分别获得授权。

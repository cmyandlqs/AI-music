# 歌词生成 Prompt - 坚持主题

> 基于《蛊真人》古月方源人物设定的古风仙侠歌词创作指南
>
> 创作时间：2026-04-17

---

## 📋 概述

本 Prompt 用于指导 AI（如 Claude、ChatGPT 等）或 mmx CLI 的 `--lyrics-optimizer` 功能，创作一首表达"坚持"主题的古风仙侠歌词。

**核心设计**：时间线叙事法（方案三）
- 主题：坚持——即使天赋平平，依然向道而行，纵死不悔
- 风格：古风仙侠
- 结构：困境篇 → 历程篇 → 觉醒篇 → 超脱篇 → 坚定篇

---

## 🎯 完整 Prompt（用于 LLM 生成歌词）

```
# 任务：创作古风仙侠主题歌词

## 背景设定
你是一位专业的古风仙侠歌词创作专家。请基于《蛊真人》中的角色"古月方源"（又称"大爱仙尊"）的人物经历，创作一首表达"坚持"主题的古风歌词。

## 主题核心
核心主题：坚持——即使天赋平平、即使遭遇无数挫折、即使举世皆敌，依然坚持向道而行，纵死不悔。

关键词：丙等资质、五百年轮回、春秋蝉、重生、坚持、希望、向道而行、见证精彩

## 歌词结构要求
请按照以下结构创作歌词，每段需包含明确的 section marker：

[intro] - 前奏（可选，2-4句氛围铺垫）
[verse 1] - 主歌第一段：困境篇
[verse 2] - 主歌第二段：历程篇
[chorus] - 副歌：觉醒篇（高潮）
[bridge] - 桥段：超脱篇（转折/升华）
[chorus] - 副歌重复：坚定篇（最终高潮）
[outro] - 尾声（可选，余韵）

## 每段详细要求

### [verse 1] - 困境篇（开篇·被质疑）
- 内容：描述开窍大典被测出"丙等资质"的绝望，被家族轻视、被世人嘲笑的处境
- 意象：资质如纸、天赋平庸、凡人嘲笑、冷眼相待
- 情绪：压抑、不甘、暗藏决心
- 参考台词："丙等资质，被家族嫌弃抛弃"
- 长度：4-6句，每句7-9字
- 押韵：建议用 an/ang 韵（寒、难、看、叹）

### [verse 2] - 历程篇（五百年挣扎）
- 内容：描述第一世辗转五域三百年的艰难困苦，落魄谷中的挣扎，最终炼成春秋蝉
- 意象：五域辗转、血泪斑驳、落魄谷、寒风、春秋蝉鸣
- 情绪：悲壮、坚韧、不屈
- 参考素材："辗转五域三百年，纵横世间两百年""落魄谷中寒风吹，春秋蝉鸣少年归"
- 长度：4-6句，每句7-9字
- 押韵：继续 an/ang 韵或转入 en/eng（尘、恨、轮）

### [chorus] - 觉醒篇（坚持的呐喊）
- 内容：重生后坚持向道的决心，表达"谁说天命定终身，我以坚持逆乾坤"的气势
- 意象：逆天改命、心向光明、希望不灭、荆棘遍野仍前行
- 情绪：激昂、爆发、不屈
- 参考台词："男儿不展凌云志，空负天生八尺躯""纵使世间荆棘遍野，我心依旧怀揣希望"
- 长度：4-6句，每句7-9字
- 押韵：转为开口音，更有力量（a/ia/ua - 涯、怕、垮、挂）

### [bridge] - 超脱篇（人生哲学）
- 内容：表达"走上一遭见证精彩"的人生态度，对生死的超脱，对道的执着
- 意象：人生如梦、见证精彩、纵死不悔、道在心中
- 情绪：超然、豁达、坚定
- 参考台词："人活在这个世界上是为了什么？无非是走上一遭见证精彩罢了""我已走在路上，纵死不悔"
- 长度：3-4句，每句7-9字
- 押韵：自由，可换韵以示转折

### [chorus] - 坚定篇（最终高潮）
- 内容：重复或副歌的变奏，表达最终证道的决心，"大爱仙尊"的自称
- 意象：仙尊之位、第十一尊者、炼天证道、无欲无惧
- 情绪：巅峰、坚定、无悔
- 参考台词："谁叫我是大爱仙尊方源呢！""无欲无惧，可谓众生"
- 长度：4-6句，每句7-9字
- 押韵：回归副歌韵脚（a/ia/ua）

### [outro] - 余韵（可选）
- 内容：简短收尾，留下回味
- 意象：年轮、轮回、希望、前行
- 情绪：悠远、希望、未完待续
- 长度：2-3句
- 押韵：自由

## 风格约束

### 语言风格
- 古风仙侠风，用词典雅但不晦涩
- 可适当使用原著术语：春秋蝉、定仙游、落魄谷、炼天、尊者、蛊仙等
- 避免过于现代的词汇（如"加油""努力"等）
- 句式整齐，每句字数相近（建议7-9字）

### 情感曲线
- [verse 1] 压抑 → [verse 2] 悲壮 → [chorus] 爆发 → [bridge] 超然 → [chorus] 巅峰
- 整体呈现"困境-坚持-超脱"的上升曲线

### 与《年轮》的关联
- 可参考《年轮》的时间主题（轮回、年轮、春秋）
- 但要有自己的原创表达，不要直接照搬

## 参考素材（可引用化用）

### 来自语录.md
- "男儿不展凌云志，空负天生八尺躯"
- "人活在这个世界上是为了什么？无非是走上一遭见证精彩罢了"
- "纵使世间荆棘遍野，我心依旧怀揣希望"
- "我已走在路上，纵死不悔"

### 来自人物分析
- "丙等资质，被家族嫌弃抛弃"
- "辗转五域三百年，纵横世间两百年"
- "资质平庸却不服输，经历无数挫折打击，独自面对整个世界的敌意"

### 来自《年轮》歌词（参考结构）
- "500年光阴沉沦" → 可化用为"五百载光阴沉沦"
- "春秋蝉鸣" → 可直接使用或化用

## 输出格式要求

请按以下格式输出歌词：

```
[intro]
（前奏歌词，如无则留空）

[verse 1]
第一句
第二句
...

[verse 2]
第一句
第二句
...

[chorus]
第一句
第二句
...

[bridge]
第一句
第二句
...

[chorus]
第一句
第二句
...

[outro]
（尾声歌词，如无则留空）
```

请开始创作，确保每段歌词都符合上述要求，整体情感连贯，主题突出。
```

---

## 🎵 音乐生成 Prompt（用于 mmx CLI）

当你使用 mmx CLI 的 `--lyrics-optimizer` 自动生成歌词时，使用以下 prompt：

```
A melancholic yet defiant 85 BPM ancient Chinese Gu-Feng ballad with orchestral elements,
featuring a deep, resonant male vocal with classical Chinese inflections, about a cultivator
with mediocre talent who persists through five hundred years of hardship and rebirth,
ultimately transcending fate through unwavering determination and hope.

The song follows a narrative arc: oppression and doubt → tragic struggle → defiant awakening
→ spiritual transcendence → ultimate conviction.

Key imagery: autumn cicada (symbol of rebirth), five hundred years of reincarnation,
mediocre talent defying heaven's will, walking a solitary path toward the Great Dao,
witnessing the wonders of existence despite all obstacles.

Production: Traditional Chinese instruments (guzheng plucking, bamboo flute, erhu for
melancholy) blended with orchestral strings for epic swells, subtle war drums building
intensity through the choruses, a contemplative pipa or dizi bridge, and a powerful,
resonant chorus with layered vocals.
```

---

## 🔧 mmx CLI 使用示例

### 方式一：自动生成歌词 + 音乐

```bash
mmx music generate \
  --prompt "A melancholic yet defiant 85 BPM ancient Chinese Gu-Feng ballad..." \
  --lyrics-optimizer \
  --genre "Gu-Feng" \
  --mood "melancholic, defiant, hopeful" \
  --vocals "deep, resonant male vocal with classical Chinese inflections" \
  --instruments "guzheng, bamboo flute, erhu, orchestral strings, war drums" \
  --bpm 85 \
  --out ~/Music/minimax-gen/$(date +%Y%m%d_%H%M%S)_persistence.mp3 \
  --quiet --non-interactive
```

### 方式二：先生成歌词，再生成音乐

**步骤 1**：使用上述 LLM Prompt 生成歌词

**步骤 2**：将生成的歌词传入 mmx CLI

```bash
mmx music generate \
  --prompt "A melancholic yet defiant 85 BPM ancient Chinese Gu-Feng ballad..." \
  --lyrics "$(cat ~/lyrics_persistence.txt)" \
  --genre "Gu-Feng" \
  --mood "melancholic, defiant, hopeful" \
  --vocals "deep, resonant male vocal with classical Chinese inflections" \
  --instruments "guzheng, bamboo flute, erhu, orchestral strings, war drums" \
  --out ~/Music/minimax-gen/$(date +%Y%m%d_%H%M%S)_persistence.mp3 \
  --quiet --non-interactive
```

---

## 📊 情感曲线参考图

```
情绪强度
  ↑
  │                    [chorus] 巅峰
  │                   ／
  │                  ／
  │     [chorus] 爆发
  │    ／            ＼        [bridge] 超然
  │   ／              ＼      ／
  │  ／                ＼    ／
  │ [verse 2] 悲壮     [chorus] 觉醒
  │ ／                  ／
  │[verse 1] 压抑      ／
  │
  └──────────────────────────────────→ 时间
```

---

## 📝 使用说明

1. **选择生成方式**：
   - 方式一：让 mmx CLI 自动生成歌词（使用 `--lyrics-optimizer`）
   - 方式二：先让 LLM 生成歌词，再传入 mmx CLI（推荐，可精确控制）

2. **调整参数**：
   - `--bpm`：调整节奏（建议 80-90，营造抒情氛围）
   - `--mood`：调整情绪词（melancholic/defiant/hopeful 可组合）
   - `--vocals`：调整人声描述（male/female, deep/clear, powerful/gentle）
   - `--instruments`：调整乐器组合

3. **迭代优化**：
   - 如果生成的歌词不符合预期，调整 LLM Prompt 中的具体要求
   - 如果音乐风格不对，调整 mmx prompt 中的 mood/vocals/instruments 描述

---

## 📚 参考资料位置

- `docs/大爱仙尊音乐创作/《年轮》-大爱仙尊.srt` - 参考歌曲歌词
- `docs/大爱仙尊音乐创作/大爱仙尊语录.md` - 经典语录
- `docs/大爱仙尊音乐创作/古月方源人物分析汇总.md` - 人物背景

---

*文档创建于 2026-04-17*

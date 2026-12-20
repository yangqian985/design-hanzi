# design-hanzi · 汉字构形设计（以物代笔）

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](LICENSE)

> **让人先读出字，再发现物件如何构成笔画。**  
> *Read the character first, then discover how themed objects form every stroke.*

`design-hanzi` 是一个面向 AI 编程与设计助手（Antigravity / Codex / Claude Code 等）的中文创意字形设计 Skill。它用于**以主题物件直接替换汉字笔画**，覆盖简体、繁体、混排、单字与长短词句，支持从逐字构形方案、生图探索、局部返修到平滑分层 SVG 矢量交付及自动结构校验的完整流程。

<p align="center">
  <img src="assets/chagan.png" alt="查干冬捕 汉字构形风格示例 / Chagan Winter Fishing Chinese Typography Showcase" width="520" />
</p>
<p align="center"><sub>内置风格参考：《查干冬捕》—— 以旗杆、雪松、冰洞、冰檐、爬犁、奔马、渔网、跃鱼与灯笼等物件直接承担笔画<br/>Built-in Reference: <em>Chagan Winter Fishing</em> — pine branches, banner, ice arch, sled, horse, fishing net, leaping fish, and lantern directly forming each Chinese stroke</sub></p>

---

## English Overview

**`design-hanzi`** is a visual-design AI Agent Skill (`SKILL.md`) for Antigravity, Codex, Claude Code, and compatible agents. It turns **Simplified, Traditional, or mixed Chinese characters, idioms, and display titles** into expressive **object-built pictorial typography**—from structural skeleton verification to clean, editable, layered SVGs.

- **Object-as-Stroke Construction**: Verifies authentic character skeletons and key stroke distinctions first, then maps themed objects directly onto strokes via interlocking, bending, and negative space (never pasting icons onto plain letterforms).
- **Controlled Local Revisions**: Turns brief art-direction feedback into targeted single-character or local edits while preserving approved layouts, proportions, and visual weight across multi-character sets.
- **Production-Ready Layered SVGs**: Includes Bezier vector guidelines (`references/vector.md`) and a built-in structural preflight checker (`scripts/check_svg.py`) to audit closed paths, grouping, and color/line-art parity before handoff to Illustrator or Figma.
- **Quick Install**: `npx skills add yangqian985/design-hanzi` (or download `design-hanzi.zip` from [Releases](https://github.com/yangqian985/design-hanzi/releases)).
- **License**: Free for personal study, research, and non-commercial use under [CC BY-NC-SA 4.0](LICENSE). For commercial licensing, contact [@yangqian985](https://github.com/yangqian985).

---

## 核心能力

- **结构优先、以物代笔**：先依据真实字样核对骨架、部件层级、关键交点、开口与易混差异（如「未／末」「日／目」「己／已／巳」），再用物件的真实形态与动作承担笔画，移走物件则笔画随之消失，避免“在普通字骨上硬贴图标”。
- **全字形与长短词句覆盖**：内置独体、左右、左中右、上下、上中下、全包围、半包围、重复叠合、交叉穿插及密笔复合字的构形规则，保留原文简繁、异体与顺序。
- **可控返修流程**：支持将“太浮夸 / 太规矩 / 认不出 / 统一画风 / 局部只改某字”等短反馈转化为精准的局部修改动作，保留已确认版本。
- **可编辑分层 SVG 与结构预检**：提供从贝塞尔轮廓规范到同源彩稿/线稿分层的交付标准，并附带 `scripts/check_svg.py` 检查闭合路径、分组、非路径元素与同源一致性。

---

## 安装方法

### 方式一：使用 `npx skills` 一键安装（推荐）

```bash
npx skills add yangqian985/design-hanzi
```

### 方式二：下载 Release 压缩包手动安装

前往本仓库的 [Releases](https://github.com/yangqian985/design-hanzi/releases) 页面下载最新版本的 `design-hanzi.zip`，解压到对应工具的技能目录：

| 工具 | 技能目录 |
| --- | --- |
| **Antigravity** | `~/.gemini/config/skills/design-hanzi` |
| **Codex** | `~/.codex/skills/design-hanzi` |
| **Claude Code** | `~/.claude/skills/design-hanzi` |

### 方式三：Git 克隆

```bash
git clone https://github.com/yangqian985/design-hanzi.git ~/.gemini/config/skills/design-hanzi
```

---

## 使用示例

安装后，直接用自然语言或点名 `design-hanzi` 发起需求即可：

- **只出构形方案**：
  > 用 `design-hanzi` 给「川流不息」做逐字构形方案，主题是江南水乡与木船，先不生图。
- **按风格参考生图**：
  > 用 `design-hanzi` 参考《查干冬捕》的平面矢量节奏，设计「瑞羊迎春」四字 2×2 效果图。
- **局部返修**：
  > 用 `design-hanzi` 修改上一版里的「春」字，其余三字和位置保持不动，让下部「日」的内横更清晰。
- **转绘可编辑分层 SVG 并自检**：
  > 用 `design-hanzi` 把定稿转成单字及合版的彩稿/线稿分层 SVG，并用脚本校验。

本地也可以直接运行预检脚本检查导出的 SVG：

```bash
python scripts/check_svg.py path/to/output.svg
# 同源彩稿与线稿配对校验
python scripts/check_svg.py color.svg line.svg --pair
```

---

## 目录结构

```text
design-hanzi/
├── SKILL.md                  # 技能核心指令与执行流程
├── agents/
│   └── openai.yaml           # 界面展示名、默认提示词与元信息配置
├── assets/
│   ├── chagan.png            # 《查干冬捕》风格参考图
│   └── icon.svg              # 技能图标
├── references/
│   ├── structure.md          # 任意汉字结构判断、易混字核对与长文本排版规范
│   ├── examples.md           # 生图指令骨架、题材迁移示例与返修动作表
│   └── vector.md             # 分层 SVG 制作、贝塞尔曲线与渲染验收标准
├── scripts/
│   └── check_svg.py          # 纯路径分层 SVG 结构预检脚本
├── README.md
└── LICENSE
```

---

## 开源协议与使用限制

本项目采用 **[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](LICENSE)** 协议发布：

- **允许**：个人学习、研究、交流、展示与非商业目的下的二次修改（须保留原作者署名并以相同协议共享）。
- **禁止**：**不得用于任何商业用途**（包括但不限于商业接单、付费课程/付费资料包打包售卖、商业产品内置或品牌商用）。

如需商业授权，请联系仓库作者 [@yangqian985](https://github.com/yangqian985)。

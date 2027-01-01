# Dark Photo Restoration Skill

A fidelity-first workflow for restoring very dark, noisy photos with an AI
image model — without letting the model reinvent the scene.

**暗光照片修复技能**：三步修复极暗、噪点重的照片，核心原则是保真——
不让 AI 模型乱加衣服、改脸、编造不存在的细节。中文说明见文末。

![Before / after demo](examples/comparison.jpg)

> Demo honesty note: the scene above is **synthetic** (drawn with Pillow by
> [`examples/make_demo.py`](examples/make_demo.py), then darkened + noised —
> no private photo is published here). "After" is only step 3
> (`brighten.py --gamma 0.55 --brightness 1.22`), the non-generative pass:
> mean brightness 16.5 → 64.6. Noise remains visible because pixel remapping
> cannot denoise; that is what the AI steps are for.

## Why three steps, not one prompt

Merging everything into a single "brighten + denoise + sharpen" prompt
degrades results and invites hallucinated detail (extra clothing, changed
faces, invented objects). This skill splits the work:

| Step | What it does | Tool |
| --- | --- | --- |
| 1. AI restoration | Strong denoise + detail recovery, composition locked. Expect a clean but still slightly dim result; that is correct, not failure. | AI image model, prompt in `SKILL.md` |
| 2. Brightness + face clarity | Second AI pass for exposure and faces, identity unchanged. | AI image model, prompt in `SKILL.md` |
| 3. Non-generative finish | Gamma curve + gentle brightness/contrast/color lifts. Pure pixel remapping, so it cannot drift faces or the scene. | `brighten.py` (this repo) |

Each step writes a new file; the original is never overwritten. Every step
is visually checked against the original before continuing.

## Quick start (step 3 only, no AI needed)

```bash
pip install Pillow
python brighten.py dark.jpg bright.jpg
```

Defaults (gamma 0.78, brightness 1.16, contrast 1.03, color 1.03) are tuned
as a finishing pass after AI restoration. For a standalone rescue of a very
dark photo, lift shadows harder:

```bash
python brighten.py dark.jpg bright.jpg --gamma 0.55 --brightness 1.22
python brighten.py --help   # all options: --contrast --color --quality
```

## Use as an agent skill

`SKILL.md` is written for AI agents (Claude Code, Codex, WorkBuddy and
similar skill systems): drop this folder into your agent's skills directory,
or paste `SKILL.md` into a chat and attach the dark photo. It contains the
triage rules, both AI prompt templates, and the red lines below.

## Red lines

- AI-upscaled text, license plates and ID numbers are **synthetic**, never
  recovered truth. Label them as such.
- Batches over 10 images: run one sample first, continue only after the
  owner accepts the look (face models can drift identity).
- Any route that uploads photos to a cloud GPU / third-party service, or
  spends paid compute, needs the owner's explicit confirmation first.
- Name ambiguous areas in the prompt ("keep the wrist as-is, add no sleeve")
  in both AI passes — models invent clothing where skin is exposed.

Full prompt templates and triage rules: see `SKILL.md`.

## Tests

```bash
python -m unittest discover -s tests
```

Covers: output brighter at same size, input file never modified, lower gamma
lifts shadows harder, PNG output, invalid-parameter handling, CLI exit codes.

## 中文说明

- **解决什么问题**：极暗、噪点重的照片，用一句话提示词让 AI「提亮+降噪+
  变清晰」，模型经常顺手编造细节（多加衣服、改脸型、多出物体）。本技能把
  修复拆成三步，每步只做一件事、每步和原图对照检查。
- **三步**：① AI 修复（强降噪+细节恢复，构图锁定，结果偏暗是正常的）；
  ② AI 提亮+人脸清晰（不改五官表情）；③ `brighten.py` 非生成式收尾
  （gamma 0.78 + 轻微提亮，纯像素映射，绝不编造）。
- **只想提亮**：`python brighten.py dark.jpg bright.jpg`，极暗图加
  `--gamma 0.55 --brightness 1.22`。
- **红线**：AI 放大出的文字/车牌/证件号是合成的、不是还原真相；批量超过
  10 张先做样张；上传云端/付费算力必须先经照片主人确认。

## Contributing

Issues and pull requests welcome — see `CONTRIBUTING.md`. Especially useful:
real before/after pairs you own the rights to, and prompt tweaks that reduce
hallucination on specific photo types.

## License

MIT

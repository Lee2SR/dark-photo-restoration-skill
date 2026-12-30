# Dark Photo Restoration Skill

A fidelity-first workflow for restoring very dark, noisy photos with an AI
image model — without letting the model reinvent the scene.

## Why three steps, not one prompt

Merging everything into a single "brighten + denoise + sharpen" prompt
degrades results and invites hallucinated detail (extra clothing, changed
faces, invented objects). This skill splits the work:

1. **AI restoration** — strong denoise + detail recovery, composition locked.
   Expect a clean but still slightly dim result; that is correct, not failure.
2. **Brightness + face clarity** — a second AI pass for exposure and faces.
3. **Non-generative finish** — `brighten.py` (Pillow gamma + gentle lifts).
   Pure pixel remapping, so it cannot drift faces or the scene.

Each step writes a new file; the original is never overwritten. Every step
is visually checked against the original before continuing.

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

## Quick start (step 3 only, no AI needed)

```bash
pip install Pillow
python brighten.py dark.jpg bright.jpg
```

## License

MIT

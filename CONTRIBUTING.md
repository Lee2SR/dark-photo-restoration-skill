# Contributing

Thanks for helping improve this skill. The core principle is fidelity:
a restoration must never invent detail that was not in the original photo.

## What helps most

- **Before/after pairs you own the rights to**, especially failure cases
  where a model hallucinated clothing, faces or objects — note the photo
  type and which prompt step went wrong.
- **Prompt tweaks** to `SKILL.md` that measurably reduce hallucination or
  identity drift, with the test photos described.
- **brighten.py improvements** that stay non-generative (pixel remapping
  only — no inpainting, no face models).

## Ground rules

- Never commit private photos of identifiable people without their consent.
  Synthetic or self-owned demo images only (see `examples/make_demo.py`).
- Keep the red lines in `SKILL.md` intact; propose changes to them in an
  issue first, with reasoning.
- Run the tests before opening a pull request:
  `python -m unittest discover -s tests`
- One logical change per commit, with a message that says what and why.

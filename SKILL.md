# Dark photo restoration — skill

## Triage first
Classify: dark/noisy (this workflow), blurry/low-res, old black-and-white,
or a whole-folder batch. One method does not fix all four.

## Step 1 — AI restoration
Prompt shape: "修复增强这张照片：它太暗、噪点很大。大幅提亮、强力降噪、提高
清晰度和细节，让画面干净清晰。保持原图完全相同的构图、人物、手势、衣物和
背景物体，不要添加、删除或改变任何内容，不要改变人物长相和姿势。真实照片
质感的修复效果。" Add one guard sentence naming any ambiguous area.

## Step 2 — brightness and face clarity
Second AI pass on the step-1 result: raise exposure without clipping,
sharpen faces without changing identity, same composition lock + guard.

## Step 3 — non-generative finish
`python brighten.py step2.jpg final.jpg` (gamma 0.78, brightness 1.16,
contrast 1.03, color 1.03, JPEG quality 94). Check highlights for clipping.

## Red lines
See README: synthetic text/plates, batch sampling, cloud-upload consent,
original file untouched, disclose that AI reconstructs small detail.

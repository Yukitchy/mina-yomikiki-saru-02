#!/bin/zsh
# 1案をcodex(ChatGPT画像生成)で描く: zsh tools/gen.sh <番号> [追加指示]。ベース tools/base.png（前ボード案1）の右手だけ変える。中身は tools/concepts.tsv
cd ~/mina-yomikiki-saru-02
n=$1; desc=$(grep "^$n	" tools/concepts.tsv | cut -f3)
P="TASK: Use your built-in image generation tool to EDIT the attached mascot logo (tools/base.png). Keep EVERYTHING identical — same monkey, same face, same big eyes with red highlight dots, same open smiling red mouth, same hair tuft, same black/beige/red/white colors, same bold black outlines, same flat vector style, same composition and size. The monkey's LEFT hand (viewer's right) stays exactly as is, cupped behind its ear with the two red sound-wave arcs — do not change it.
CHANGE ONLY the monkey's RIGHT hand (viewer's LEFT side, currently resting on the cheek) and the arm attached to it, so the monkey looks like it is straining its eyes to watch closely:
$desc
The hand must be drawn in the same style (beige hand, black outline, black arm) and read clearly even at 32px. Colors ONLY black #111111, red #B3261E, white #FFFFFF, beige #EFE6DA. No text, no new objects, no shadows, no gradients.
OUTPUT: ONE square 1024x1024 PNG with a TRANSPARENT background (or pure flat white #FFFFFF if transparency is impossible). Save it as gen/$n.png.
$2"
codex exec --skip-git-repo-check --sandbox workspace-write "$P" -i tools/base.png < /dev/null > gen/$n.log 2>&1
ls -la gen/$n.png

---
title: "Rotate and Flip Image Online"
listTitle: "Rotate and flip"
description: "Rotate a photo 90, 180 or 270 degrees and flip it horizontally or vertically. Fix sideways phone photos and mirrored selfies in your browser."
category: Tools
type: tool
appCategory: MultimediaApplication
order: 4
featured: true
date: 2026-12-01
answer: "Choose the photo, pick 90 degrees to turn it a quarter clockwise (270 for anticlockwise) and tick Flip horizontal to un-mirror a selfie, then download."
faq:
  - q: "Does rotating reduce quality?"
    a: "Rotating by 90, 180 or 270 degrees keeps every pixel. Saving as JPG applies light compression, so pick PNG if you need it to be exact."
---

<div class="tool" data-tool="rotate">
<label>Choose a photo<input type="file" accept="image/*"></label>
<div class="work" hidden>
<div class="row"><label>Rotate<select name="angle"><option value="0">0°</option><option value="90">90° clockwise</option><option value="180">180°</option><option value="270">90° anticlockwise</option></select></label><label>Download as<select name="format"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WebP</option></select></label></div>
<label style="text-transform:none;letter-spacing:0;font-weight:500"><input type="checkbox" name="fliph" style="width:auto;margin-right:6px">Flip horizontal (mirror)</label>
<label style="text-transform:none;letter-spacing:0;font-weight:500"><input type="checkbox" name="flipv" style="width:auto;margin-right:6px">Flip vertical</label>
<p class="info credit"></p>
<canvas style="max-width:100%;max-height:520px;margin-top:16px;border:1px solid var(--line);background:repeating-conic-gradient(#eee 0 25%,#fff 0 50%) 0 0/16px 16px"></canvas>
<p style="margin-top:16px"><a class="btn dl" href="#" download>Download image</a></p>
</div>
</div>
<script src="/editor.js" defer></script>

## Why photos come out sideways

Phones store a rotation note inside the photo instead of turning the pixels. Some websites ignore that note, so the photo shows sideways. Rotating here and downloading saves the pixels the right way round, so it displays correctly everywhere.

## Why selfies look mirrored

Front cameras often save a mirrored image. Tick **Flip horizontal** to see it the way other people see you, which also makes any text in the photo readable.

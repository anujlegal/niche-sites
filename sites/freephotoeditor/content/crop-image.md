---
title: "Crop Image Online: Square, 4:5, 16:9 and More"
listTitle: "Crop image"
description: "Crop a photo to a square, 4:5, 9:16, 16:9 or 3:2 ratio and move the frame to choose what stays. Free browser tool, no upload."
category: Tools
type: tool
appCategory: MultimediaApplication
order: 2
featured: true
date: 2026-12-01
answer: "Choose a photo, pick the ratio you need (1:1 for a square, 4:5 for portrait posts, 16:9 for video thumbnails), slide the frame to the part you want to keep, then download."
faq:
  - q: "How do I crop a photo into a square?"
    a: "Pick the 1:1 ratio, slide the frame to centre your subject and download."
  - q: "Will cropping lower the resolution?"
    a: "Cropping removes the outer parts, so the result has fewer pixels than the original, but the pixels you keep are unchanged."
---

<div class="tool" data-tool="crop">
<label>Choose a photo<input type="file" accept="image/*"></label>
<div class="work" hidden>
<div class="row"><label>Ratio<select name="ratio"><option value="1:1">1:1 Square</option><option value="4:5">4:5 Portrait</option><option value="3:4">3:4 Portrait</option><option value="9:16">9:16 Story</option><option value="16:9">16:9 Wide</option><option value="3:2">3:2 Photo</option><option value="2:3">2:3 Print</option></select></label><label>Download as<select name="format"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WebP</option></select></label></div>
<div class="row"><label>Move left / right<input name="x" type="range" min="0" max="100" value="50"></label><label>Move up / down<input name="y" type="range" min="0" max="100" value="50"></label></div>
<p class="info credit"></p>
<canvas style="max-width:100%;max-height:520px;margin-top:16px;border:1px solid var(--line);background:repeating-conic-gradient(#eee 0 25%,#fff 0 50%) 0 0/16px 16px"></canvas>
<p style="margin-top:16px"><a class="btn dl" href="#" download>Download image</a></p>
</div>
</div>
<script src="/editor.js" defer></script>

## Which crop ratio should I use?

| Ratio | Best for |
| --- | --- |
| 1:1 | Profile pictures, product shots |
| 4:5 | Portrait social posts |
| 9:16 | Stories, reels, phone wallpapers |
| 16:9 | Video thumbnails, presentations, website banners |
| 3:2 | Standard camera photos and 6 × 4 inch prints |

The crop keeps the largest possible area of your photo at the ratio you pick, so you lose as little as possible.

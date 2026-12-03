---
title: "Instagram Photo Resizer: Fit Photos Without Cropping"
listTitle: "Fit photo to Instagram frame"
description: "Fit any photo into an Instagram square, portrait or story frame without cropping, with a white, black or custom border. Free, in your browser."
category: Tools
type: tool
appCategory: MultimediaApplication
order: 6
featured: true
date: 2026-12-01
answer: "Pick the frame size, choose Fit to keep the whole photo with a border around it (or Fill to crop it to the frame), choose the border colour and download a ready-to-post image."
faq:
  - q: "What size is an Instagram portrait post?"
    a: "A portrait post is commonly 1080 × 1350 pixels (4:5). Taller 3:4 posts at 1080 × 1440 are also used."
  - q: "Will this reduce quality?"
    a: "Images are drawn at full resolution into the frame. Saving as PNG or JPG at 90% or more keeps them sharp."
---

<div class="tool" data-tool="frame">
<label>Choose a photo<input type="file" accept="image/*"></label>
<div class="work" hidden>
<div class="row"><label>Frame<select name="preset"><option value="1080x1350">Portrait post 1080 × 1350</option><option value="1080x1080">Square post 1080 × 1080</option><option value="1080x1440">Tall post 1080 × 1440</option><option value="1080x1920">Story or reel 1080 × 1920</option><option value="1280x720">YouTube thumbnail 1280 × 720</option></select></label><label>Mode<select name="fit"><option value="fit">Fit (add border)</option><option value="fill">Fill (crop)</option></select></label><label>Border colour<input name="bg" type="color" value="#ffffff" style="height:44px;padding:4px"></label></div>
<div class="row"><label>Download as<select name="format"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WebP</option></select></label><label>Quality<input name="q" type="range" min="60" max="100" value="92"></label></div>
<p class="info credit"></p>
<canvas style="max-width:100%;max-height:520px;margin-top:16px;border:1px solid var(--line);background:repeating-conic-gradient(#eee 0 25%,#fff 0 50%) 0 0/16px 16px"></canvas>
<p style="margin-top:16px"><a class="btn dl" href="#" download>Download image</a></p>
</div>
</div>
<script src="/editor.js" defer></script>

## Why use a border?

Social apps crop photos that do not match their frame. Fitting the photo inside the frame with a plain border means the whole picture shows, including a wide landscape shot in a portrait post.

Frame sizes change from time to time, so check the app's own help pages if a post looks cropped.

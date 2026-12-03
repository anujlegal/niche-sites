---
title: "Compress Image: Reduce Photo File Size Online"
listTitle: "Compress image"
description: "Make JPG, PNG and WebP images smaller in KB without visible quality loss. Set the quality and maximum width, see the new file size, download. No upload."
category: Tools
type: tool
appCategory: MultimediaApplication
order: 3
featured: true
date: 2026-12-01
answer: "To shrink a photo's file size, save it as JPG or WebP at about 75 to 85% quality and cap the width at what you actually need, such as 1600 px for a website. That usually cuts the file by 60 to 90% with no visible difference."
faq:
  - q: "How do I reduce an image to under 100 KB?"
    a: "Choose JPG or WebP, set the max width to about 1000 px and lower the quality until the size shown is below 100 KB."
  - q: "Why does PNG not compress here?"
    a: "PNG is lossless, so it cannot be squeezed with a quality setting. Save photos as JPG or WebP instead."
---

<div class="tool" data-tool="compress">
<label>Choose a photo<input type="file" accept="image/*"></label>
<div class="work" hidden>
<div class="row"><label>Download as<select name="format"><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select></label><label>Quality<input name="q" type="range" min="30" max="100" value="80"></label><label>Max width (px)<input name="maxw" type="number" value="1600" min="100"></label></div>
<p class="info credit"></p>
<canvas style="max-width:100%;max-height:520px;margin-top:16px;border:1px solid var(--line);background:repeating-conic-gradient(#eee 0 25%,#fff 0 50%) 0 0/16px 16px"></canvas>
<p style="margin-top:16px"><a class="btn dl" href="#" download>Download image</a></p>
</div>
</div>
<script src="/editor.js" defer></script>

## How much can you compress a photo?

Most phone photos are 3 to 6 MB because they are saved at high quality and full camera resolution. For a website, an email or a form upload, you rarely need either.

- **Quality 80 to 85%** looks the same as the original to most people.
- **Quality 60 to 70%** is fine for thumbnails and previews.
- **WebP** is usually 25 to 35% smaller than JPG at the same visual quality.

The file size shows under the preview, so you can move the slider until it is under the limit you need, for example 100 KB, 200 KB or 1 MB.

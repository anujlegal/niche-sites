---
title: "Resize Image Online: Change Photo Size in Pixels"
listTitle: "Resize image"
description: "Resize any photo to exact pixel dimensions in your browser. Keep the aspect ratio, pick JPG, PNG or WebP, and download. Free, no upload, no sign-up."
category: Tools
type: tool
appCategory: MultimediaApplication
order: 1
featured: true
date: 2026-12-01
answer: "Choose your photo, type the new width or height in pixels, keep Lock aspect ratio ticked so it does not stretch, then download. The resize happens on your device, so nothing is uploaded."
faq:
  - q: "Does resizing reduce quality?"
    a: "Shrinking an image keeps it sharp. Enlarging beyond the original size makes it softer because new pixels have to be guessed."
  - q: "Are my photos uploaded?"
    a: "No. The editor runs in your browser using the canvas feature, so your photo never leaves your device."
  - q: "What is the best format after resizing?"
    a: "Use JPG for photos, PNG for screenshots or images with text, and WebP when you want the smallest file for a website."
---

<div class="tool" data-tool="resize">
<label>Choose a photo<input type="file" accept="image/*"></label>
<div class="work" hidden>
<div class="row"><label>Width (px)<input name="w" type="number" min="1"></label><label>Height (px)<input name="h" type="number" min="1"></label></div>
<label style="text-transform:none;letter-spacing:0;font-weight:500"><input type="checkbox" name="lock" checked style="width:auto;margin-right:6px">Lock aspect ratio</label>
<div class="row"><label>Download as<select name="format"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WebP</option></select></label><label>Quality (JPG/WebP)<input name="q" type="range" min="40" max="100" value="92"></label></div>
<p class="info credit"></p>
<canvas style="max-width:100%;max-height:520px;margin-top:16px;border:1px solid var(--line);background:repeating-conic-gradient(#eee 0 25%,#fff 0 50%) 0 0/16px 16px"></canvas>
<p style="margin-top:16px"><a class="btn dl" href="#" download>Download image</a></p>
</div>
</div>
<script src="/editor.js" defer></script>

## How to resize an image

1. Click **Choose a photo** and pick a JPG, PNG, WebP or HEIC image your browser can open.
2. Type the new **width** or **height** in pixels. With the ratio locked, the other side updates for you.
3. Pick a format and press **Download image**.

## Common sizes

| Use | Size in pixels |
| --- | --- |
| Website banner | 1920 × 1080 |
| Blog image | 1200 × 675 |
| Email header | 600 × 200 |
| Profile picture | 400 × 400 |
| Passport-style photo for screens | 600 × 600 |

Making a photo smaller keeps it sharp. Making it much larger than the original will look soft, because the editor cannot invent detail that was never captured.

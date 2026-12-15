---
title: 'Pixelate Image: Hide Faces and Number Plates Online'
listTitle: Pixelate image
description: Pixelate faces, number plates or a whole photo in your browser, or cover private details with a solid box. Drag, set the block size and download. No upload.
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 17
answer: "To pixelate part of an image, choose your photo above, drag over each face or number plate, set the block size and download. Choose Whole photo for a retro pixel look. For text that must stay secret, such as card numbers or passwords, switch to Solid box, because pixelated text can sometimes be worked back out."
date: 2026-12-15
faq:
- q: How do I pixelate a face?
  a: Choose your photo, drag a box or oval over the face and raise the block size until only a few large squares cover it. Repeat for every face, then download.
- q: How do I hide a number plate in a photo?
  a: Drag a rectangle over the whole plate. Use Solid box if you want to be sure it cannot be read, since plates use a small set of characters in a known layout.
- q: Can pixelation be reversed?
  a: For text, sometimes. Security researchers at Bishop Fox released a tool in 2022 that recovers pixelated text by guessing characters and comparing the result. A solid box removes the detail completely.
- q: Is pixelating better than blurring?
  a: They hide about the same amount at a strong setting. Pixelation makes it obvious that something was hidden on purpose, while blur looks softer. Neither is as safe as a solid box for text.
- q: Are my photos uploaded?
  a: No. The photo is opened and edited inside your browser, and the finished copy is saved straight to your device.
sources:
- title: 'Bishop Fox: Never, Ever, Ever Use Pixelation for Redacting Text (2022)'
  url: https://bishopfox.com/blog/unredacter-tool-never-pixelation
---

<div class="tool" data-areas="pixelate">
<label>Choose a photo<input type="file" accept="image/*"></label>
<div class="row"><label>Effect<select name="style"><option value="pixel">Pixelate</option><option value="solid">Solid box</option></select></label><label>Apply to<select name="where"><option value="in">The marked areas</option><option value="all">The whole photo</option></select></label><label>Area shape<select name="shape"><option value="rect">Rectangle</option><option value="oval">Oval</option></select></label><label>Block size<input name="s" type="range" min="0.5" max="12" step="0.5" value="3"></label><label>Box colour (solid box only)<input name="col" type="color" value="#000000"></label></div>
<p class="info">Showing a sample image. Choose a photo, then drag on it to mark an area. Nothing is uploaded.</p>
<canvas aria-label="Photo preview, drag to mark an area" style="width:100%;height:auto;display:block;border:1px solid var(--line);margin:12px 0;touch-action:pinch-zoom"></canvas>
<p class="dim"></p>
<div class="row"><label>Download as<select name="fmt"><option value="jpg">JPG (smaller file)</option><option value="png">PNG (best quality)</option></select></label></div>
<p style="display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 0"><button type="button" class="save">Download image</button><button type="button" name="undo">Undo last area</button><button type="button" name="clear">Clear areas</button></p>
</div>
<script src="/areas.js"></script>

## How to pixelate part of a photo

1. Click **Choose a photo**.
2. **Drag on the photo** over each face, plate or screen. The dashed outline is not saved.
3. Adjust **Block size**. Bigger blocks hide more.
4. Use **Undo last area** if you miss, then click **Download image**.

## What block size should I use?

Block size is a percentage of the photo's shorter side. On a 4000 × 3000 px photo, 3% makes blocks of 90 px.

| Subject | Block size | Result |
| --- | --- | --- |
| Small faces in a crowd | 2% to 3% | Features disappear |
| One face filling the frame | 6% to 12% | Only broad colour is left |
| Retro pixel art look, whole photo | 1% to 2% | Picture still readable |
| Card numbers, passwords, addresses | Use Solid box | Nothing left to recover |

A good test is to count the squares across a face. If there are more than about eight, people who know the person may still recognise them.

## When should you use a solid box instead?

Use it for anything made of letters or numbers that could cause harm if read: bank cards, passports, tickets with barcodes, addresses, login screens. Each pixel block keeps the average colour of what was under it. In a known font, that can be enough to test guesses against. Bishop Fox, the security firm that published a tool for this, advises using black bars and nothing else when you redact text.

With **Solid box**, every pixel in the marked area is replaced by one flat colour. The download is a normal flat image, so there is no layer to peel off.

## Other places private details hide

- **Reflections** in windows, sunglasses and car paint.
- **Second copies**, such as a number plate on the back of another car or an address on a parcel.
- **Barcodes and QR codes**, which can hold a name or booking number.
- **The original file.** Share the downloaded copy, not the first photo.

Prefer a softer look? Use [blur part of an image](/blur-part-of-image/), which can also blur the background. To cut the detail out entirely, try the [crop tool](/crop-image/), and to shrink the result for messaging use the [image compressor](/compress-image/).

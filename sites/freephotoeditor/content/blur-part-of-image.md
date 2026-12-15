---
title: 'Blur Part of an Image: Free Online Tool, No Upload'
listTitle: Blur part of image
description: Blur part of a photo in your browser. Drag over a face, sign or screen, or blur the background and keep the subject sharp. Free, no sign-up, nothing uploaded.
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 16
answer: "To blur part of an image, choose your photo above, then drag on the picture over each part you want to hide. Pick a rectangle or oval, set the blur strength and download a JPG or PNG. Switch to Everything else to blur the background and keep the marked subject sharp. The photo is edited on your device and is never uploaded."
date: 2026-12-15
faq:
- q: How do I blur a face in a photo?
  a: Set the shape to Oval, drag from the top corner of the head to the opposite corner, then raise the strength until you cannot recognise the person. Repeat for each face and download.
- q: Can I blur the background instead?
  a: Yes. Set Blur to Everything else and drag an oval or rectangle around your subject. The area you mark stays sharp and the rest is blurred. It follows a simple shape, not the exact outline of the person.
- q: Can someone remove the blur from my photo?
  a: The download contains only the blurred pixels, with no hidden layer underneath. But a light blur over text or numbers can sometimes be worked out, so cover passwords, card numbers and addresses with a solid box instead.
- q: Does it work on a phone?
  a: Yes, in a modern mobile browser. Drag with one finger to mark an area. To scroll the page, swipe outside the picture.
- q: How many areas can I blur?
  a: As many as you like. Undo last area removes the most recent one and Clear areas starts again.
sources:
- title: 'Bishop Fox: Never, Ever, Ever Use Pixelation for Redacting Text (2022)'
  url: https://bishopfox.com/blog/unredacter-tool-never-pixelation
---

<div class="tool" data-areas="blur">
<label>Choose a photo<input type="file" accept="image/*"></label>
<div class="row"><label>Area shape<select name="shape"><option value="rect">Rectangle</option><option value="oval">Oval</option></select></label><label>Blur<select name="where"><option value="in">The marked areas</option><option value="out">Everything else (background)</option><option value="all">The whole photo</option></select></label><label>Edges<select name="soft"><option value="0">Sharp</option><option value="1">Soft</option></select></label><input type="hidden" name="style" value="blur"><label>Blur strength<input name="s" type="range" min="0.5" max="10" step="0.5" value="4"></label></div>
<p class="info">Showing a sample image. Choose a photo, then drag on it to mark an area. Nothing is uploaded.</p>
<canvas aria-label="Photo preview, drag to mark an area" style="width:100%;height:auto;display:block;border:1px solid var(--line);margin:12px 0;touch-action:pinch-zoom"></canvas>
<p class="dim"></p>
<div class="row"><label>Download as<select name="fmt"><option value="jpg">JPG (smaller file)</option><option value="png">PNG (best quality)</option></select></label></div>
<p style="display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 0"><button type="button" class="save">Download image</button><button type="button" name="undo">Undo last area</button><button type="button" name="clear">Clear areas</button></p>
</div>
<script src="/areas.js"></script>

## How to blur part of a picture

1. Click **Choose a photo**.
2. Choose **Rectangle** for signs, screens and documents, or **Oval** for faces.
3. **Drag on the photo** to mark each area. The dashed outline is only a guide and is not saved.
4. Move **Blur strength** until the detail is gone.
5. Click **Download image**.

## How much blur do you need?

Strength is a share of the photo's shorter side, so the same setting looks similar on small and large photos.

| What you are blurring | Suggested strength | Edges |
| --- | --- | --- |
| Background behind a person | 1% to 2% | Soft |
| A stranger's face in a crowd | 3% to 5% | Sharp or soft |
| A large face close to the camera | 6% to 10% | Soft |
| Shop signs and street names | 4% to 8% | Sharp |

Zoom in on the downloaded file before you share it. If you can still guess what is there, go stronger.

## Is blurring safe for private information?

Blur is fine for keeping strangers and clutter out of a casual photo. It is a weaker choice for text. Security firm Bishop Fox showed that pixelated text can be worked back out, warns against blurring text too, and recommends solid black bars. For bank details, ID numbers, passwords or number plates, use the **solid box** option in our [pixelate image tool](/pixelate-image/), which replaces the pixels completely.

Also check the rest of the picture. Reflections, name badges, letters on a table and a second copy of the same number are easy to miss.

## How to blur the background of a photo

1. Set **Blur** to **Everything else (background)**.
2. Set **Area shape** to **Oval** and **Edges** to **Soft**.
3. Drag around your subject with a little space to spare. Add a second area for shoulders or a pet.
4. Keep the strength low, around 1% to 2%, for a natural look.

## What happens to the photo?

Your browser opens the photo, blurs it on your device and saves a new copy at the original width and height. Your original file is not changed. To trim the edges first, use the [crop tool](/crop-image/). To add your name afterwards, try [add watermark](/add-watermark-to-photo/), and to make the file smaller use the [image compressor](/compress-image/).

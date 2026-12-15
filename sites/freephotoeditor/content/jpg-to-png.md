---
title: 'JPG to PNG Converter: Free Online, No Upload'
listTitle: JPG to PNG
description: Convert JPG or JPEG photos to PNG in your browser. Pick several files at once, see the new size and download. Free, no sign-up, and nothing is uploaded.
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 18
answer: "To convert JPG to PNG, choose one or more .jpg or .jpeg files above and click Download PNG next to each one. The conversion runs in your browser, so nothing is uploaded. The picture looks the same and keeps its width and height, but the PNG file is usually several times larger because PNG stores every pixel without lossy compression."
date: 2026-12-15
faq:
- q: Does converting JPG to PNG improve quality?
  a: No. PNG keeps exactly what is in the JPG, including any blur or blocky marks already there. What you gain is that later edits and saves in PNG will not add new compression damage.
- q: Will the PNG have a transparent background?
  a: No. A JPG has no transparency, so the PNG starts with the same solid background. PNG can hold transparency, but you would need to remove the background in a separate step.
- q: Why is my PNG so much bigger than the JPG?
  a: JPG throws away fine detail to save space, and PNG does not. Photos have a lot of small colour changes, which PNG cannot pack tightly, so a much larger file is normal.
- q: Is JPEG the same as JPG?
  a: Yes. They are the same format. The three-letter version dates from older Windows systems that only allowed three letters in a file extension.
- q: Can I convert several JPGs at once?
  a: Yes. Select them together in the file picker, then use Download all. Your browser may ask for permission to save more than one file.
---

<div class="tool" id="cv2png">
<label>Choose JPG images (you can pick several)<input id="files" type="file" accept="image/jpeg,.jpg,.jpeg,.jfif" multiple></label>
<p class="info" id="info">Your images stay on your device. Nothing is uploaded.</p>
<p><button type="button" id="all" hidden>Download all</button></p>
<div id="list"></div>
</div>
<script>
(function(){var fi=document.getElementById("files"),list=document.getElementById("list"),info=document.getElementById("info"),all=document.getElementById("all"),items=[];
function size(b){return b>=1048576?(b/1048576).toFixed(1)+" MB":Math.max(1,Math.round(b/1024))+" KB"}
function next(i){if(i>=items.length)return;var it=items[i],im=new Image(),src=URL.createObjectURL(it.f);
im.onload=function(){var c=document.createElement("canvas");c.width=im.naturalWidth;c.height=im.naturalHeight;c.getContext("2d").drawImage(im,0,0);URL.revokeObjectURL(src);
c.toBlob(function(b){if(b){it.url=URL.createObjectURL(b);it.img.src=it.url;it.a.href=it.url;it.a.download=it.name+".png";it.a.style.display="";it.p.textContent=it.name+".png · "+c.width+" × "+c.height+" px · "+size(b.size)+" (was "+size(it.f.size)+")"}else it.p.textContent=it.f.name+": too large for this browser to convert.";done();next(i+1)},"image/png")};
im.onerror=function(){URL.revokeObjectURL(src);it.p.textContent=it.f.name+": this browser cannot open this file.";done();next(i+1)};im.src=src}
function done(){var n=items.filter(function(x){return x.url}).length;info.textContent=n+" of "+items.length+" converted on your device.";all.hidden=n<2}
fi.addEventListener("change",function(){items.forEach(function(x){if(x.url)URL.revokeObjectURL(x.url)});list.innerHTML="";all.hidden=true;
items=[].slice.call(fi.files).map(function(f){var it={f:f,name:f.name.replace(/\.[^.]+$/,"")},d=document.createElement("div");d.style.cssText="display:flex;gap:14px;align-items:center;border-top:1px solid var(--line);padding:12px 0;flex-wrap:wrap";
it.img=document.createElement("img");it.img.alt="";it.img.style.cssText="width:96px;height:72px;object-fit:contain;border:1px solid var(--line)";it.p=document.createElement("p");it.p.style.cssText="margin:0;flex:1;min-width:180px;font-size:15px";it.p.textContent=f.name+": converting";
it.a=document.createElement("a");it.a.className="btn dl";it.a.textContent="Download PNG";it.a.style.display="none";d.appendChild(it.img);d.appendChild(it.p);d.appendChild(it.a);list.appendChild(d);return it});
if(items.length)next(0)});
all.addEventListener("click",function(){items.filter(function(x){return x.url}).forEach(function(x,i){setTimeout(function(){x.a.click()},i*400)})})})();
</script>

## How to convert JPG to PNG

1. Click **Choose JPG images** and select one or more files.
2. Wait a moment while each one is converted. Large camera photos take longer.
3. Click **Download PNG** next to a file, or **Download all**.

## When should you convert JPG to PNG?

- **You plan to edit the picture several times.** Every JPG save loses a little more detail. PNG does not.
- **An upload form or app only accepts PNG.**
- **You want to add transparency later**, for example after cutting out a logo or rounding the corners.
- **You are adding sharp text or lines** on top of a photo. PNG keeps those edges crisp.

If you only want to share or email a photo, stay with JPG. The PNG will look the same and take up more space.

## JPG vs PNG at a glance

| | JPG | PNG |
| --- | --- | --- |
| Compression | Lossy | Lossless |
| Best for | Photos | Logos, screenshots, text, graphics |
| Transparency | No | Yes |
| File size for photos | Small | Often several times larger |
| Quality after repeated saves | Drops | Stays the same |

## What to do next

- Give the PNG see-through rounded corners with the [round corners tool](/round-corners-image/).
- File too big? Set new dimensions with the [image resizer](/resize-image/).
- Need to go back? Use the [PNG to JPG converter](/png-to-jpg/). If your file is a WebP, use [WebP to JPG](/webp-to-jpg/).

---
title: 'Round Corners of an Image: Free Tool, No Upload'
listTitle: Round corners
description: Round the corners of any image in your browser. Set the corner radius, keep a transparent background or fill it with a colour, and download a PNG. Nothing is uploaded.
category: Tools
type: tool
appCategory: MultimediaApplication
order: 13
answer: "To round the corners of an image, choose it above and drag the corner radius. The radius is a percentage of the shorter side: 5% to 10% gives soft card corners, and 50% turns a square image into a circle. Download as PNG to keep the corners transparent, or JPG with a background colour. It all runs in your browser, so nothing is uploaded."
date: 2026-12-04
faq:
- q: How do I make a picture with rounded corners?
  a: Choose the picture, set the radius and click Download. Keep the format on PNG so the cut-off corners are transparent and the image sits cleanly on any background.
- q: Why do my rounded corners turn black or white?
  a: JPG cannot store transparency, so the corners must be filled with a colour. Pick PNG to keep them see-through, or choose a JPG background colour that matches where the image will be used.
- q: How do I make an image a circle?
  a: Crop it to a square first with the [crop tool](/crop-image/), then set the radius to 50%. On a rectangle, 50% gives a pill shape with fully round ends.
- q: What radius do apps and websites use?
  a: There is no single standard. Profile cards and buttons often look right at about 5% to 15% of the shorter side, so try a few values and compare the preview.
---

<div class="tool" id="rnd">
<label>Choose an image<input id="f" type="file" accept="image/*"></label>
<div class="row"><label>Corner radius (% of shorter side)<input id="r" type="range" min="0" max="50" value="10" step="0.5"></label><label>Download as<select id="fmt"><option value="png" selected>PNG (transparent corners)</option><option value="jpg">JPG (filled corners)</option></select></label><label>JPG corner colour<input id="bg" type="color" value="#ffffff"></label></div>
<p class="info" id="info">Showing a sample image. Choose an image to round your own. Nothing is uploaded.</p>
<canvas id="cv" style="width:100%;height:auto;display:block;margin:12px 0;background:repeating-conic-gradient(#ddd 0 25%,#fff 0 50%) 0 0/12px 12px"></canvas>
<p class="info" id="dim"></p>
<a class="btn" id="dl" href="#">Download image</a>
</div>
<script>
function cornerRadius(w,h,pct){pct=Math.min(Math.max(pct,0),50);return Math.min(w,h)*pct/100}
(function(){var $=function(id){return document.getElementById(id)},cv=$("cv"),img=null,name="image";
function sample(){var c=document.createElement("canvas");c.width=1200;c.height=800;var x=c.getContext("2d"),g=x.createLinearGradient(0,0,1200,0);g.addColorStop(0,"#8e44ad");g.addColorStop(1,"#3498db");x.fillStyle=g;x.fillRect(0,0,1200,800);x.fillStyle="rgba(255,255,255,.35)";for(var i=0;i<6;i++){x.fillRect(i*220,0,100,800)}return c}
function path(x,w,h,r){x.beginPath();x.moveTo(r,0);x.arcTo(w,0,w,h,r);x.arcTo(w,h,0,h,r);x.arcTo(0,h,0,0,r);x.arcTo(0,0,w,0,r);x.closePath()}
function draw(){var src=img||sample(),w=src.naturalWidth||src.width,h=src.naturalHeight||src.height,r=cornerRadius(w,h,parseFloat($("r").value)),jpg=$("fmt").value==="jpg";cv.width=w;cv.height=h;var x=cv.getContext("2d");x.clearRect(0,0,w,h);
if(jpg){x.fillStyle=$("bg").value;x.fillRect(0,0,w,h)}x.save();path(x,w,h,r);x.clip();x.drawImage(src,0,0);x.restore();$("dim").textContent="Radius "+Math.round(r)+" px on a "+w+" × "+h+" px image"}
$("dl").addEventListener("click",function(e){e.preventDefault();var jpg=$("fmt").value==="jpg";cv.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-rounded."+(jpg?"jpg":"png");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},jpg?"image/jpeg":"image/png",.92)});
$("f").addEventListener("change",function(){var fl=this.files[0];if(!fl)return;name=fl.name.replace(/\.[^.]+$/,"");var rd=new FileReader();rd.onload=function(){var im=new Image();im.onload=function(){img=im;$("info").textContent=fl.name+" · editing on your device.";draw()};im.onerror=function(){$("info").textContent="This browser cannot open that file. Try a JPG or PNG."};im.src=rd.result};rd.readAsDataURL(fl)});
document.querySelectorAll("#rnd input:not([type=file]),#rnd select").forEach(function(i){i.addEventListener("input",draw)});draw()})();
</script>

## How to round the corners of an image

1. Click **Choose an image** and pick a JPG, PNG or WebP file.
2. Drag **Corner radius** until the preview looks right. The checkerboard shows which parts will be transparent.
3. Keep **PNG** for transparent corners. Choose **JPG** only if you need a smaller file, and set the corner colour to match your background.
4. Click **Download image**.

## What corner radius should I pick?

The radius is a share of the image's shorter side. On a 1200 × 800 px image the shorter side is 800 px:

| Radius | Pixels on 1200 × 800 | Shape |
| --- | --- | --- |
| 2% | 16 px | Barely softened |
| 5% | 40 px | Subtle, like a photo print |
| 10% | 80 px | Card or app tile |
| 25% | 200 px | Very rounded |
| 50% | 400 px | Pill shape (a circle on a square image) |

## PNG or JPG for rounded corners?

| | PNG | JPG |
| --- | --- | --- |
| Corners | Transparent | Filled with a colour |
| Best for | Websites, slides, stickers, logos | Email or forms that only accept JPG |
| File size | Larger | Smaller |

If the PNG is too heavy for a website, shrink it with the [image compressor](/compress-image/) or [resize it](/resize-image/) to the width you need.

## Ideas for rounded images

- Profile pictures: crop to a square, then use 50% for a circle.
- Presentation slides: 5% corners make screenshots look neat.
- Framed card look: [add a border](/add-border-to-photo/) first, then round the corners.

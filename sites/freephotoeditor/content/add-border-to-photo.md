---
title: 'Add Border to Photo: Free Frame Tool, No Upload'
listTitle: Add border
description: Add a border or frame to a photo in your browser. Choose the thickness and colour, or pad the image to a square for Instagram with no cropping. Free, nothing uploaded.
category: Tools
type: tool
appCategory: MultimediaApplication
order: 12
answer: "To add a border to a photo, choose your image above, set the border thickness as a percentage of the shorter side (3% to 5% looks like a classic print frame) and pick a colour. Tick the square option to pad a portrait or landscape photo into a square without cropping it. Download as PNG or JPG. The photo is edited on your device."
date: 2026-12-04
faq:
- q: How do I add a white border to a photo?
  a: Choose your photo, leave the colour on white and set the thickness. 4% of the shorter side gives a clean gallery-style frame. Click Download and you are done.
- q: How do I post a full photo on Instagram without cropping?
  a: Turn on Make square. The tool adds border space to the short sides so the whole photo fits inside a square, which Instagram will not crop.
- q: Why is the border thickness a percentage?
  a: A fixed number of pixels looks thin on a large camera photo and thick on a small one. A percentage of the shorter side keeps the frame looking the same whatever the size.
- q: Does adding a border make the image bigger?
  a: Yes. The border is added around the outside, so the photo itself is not cut or shrunk. The new width and height are shown under the preview.
---

<div class="tool" id="brd">
<label>Choose a photo<input id="f" type="file" accept="image/*"></label>
<div class="row"><label>Border thickness (% of shorter side)<input id="bw" type="range" min="0" max="25" value="4" step="0.5"></label><label>Border colour<input id="bc" type="color" value="#ffffff"></label><label>Make square (no crop)<select id="sq"><option value="0" selected>No</option><option value="1">Yes</option></select></label><label>Download as<select id="fmt"><option value="jpg">JPG (smaller file)</option><option value="png">PNG (best quality)</option></select></label></div>
<p class="info" id="info">Showing a sample image. Choose a photo to frame your own. Nothing is uploaded.</p>
<canvas id="cv" style="width:100%;height:auto;display:block;border:1px solid var(--line);margin:12px 0;background:repeating-conic-gradient(#eee 0 25%,#fff 0 50%) 0 0/12px 12px"></canvas>
<p class="info" id="dim"></p>
<a class="btn" id="dl" href="#">Download image</a>
</div>
<script>
function borderGeom(w,h,pct,square){var b=Math.round(Math.min(w,h)*pct/100),cw=w+2*b,ch=h+2*b;if(square){var s=Math.max(cw,ch);cw=s;ch=s}return{b:b,cw:cw,ch:ch,dx:Math.round((cw-w)/2),dy:Math.round((ch-h)/2)}}
(function(){var $=function(id){return document.getElementById(id)},cv=$("cv"),img=null,name="photo";
function sample(){var c=document.createElement("canvas");c.width=1200;c.height=800;var x=c.getContext("2d"),g=x.createLinearGradient(0,0,1200,800);g.addColorStop(0,"#16a085");g.addColorStop(1,"#f4d03f");x.fillStyle=g;x.fillRect(0,0,1200,800);x.fillStyle="rgba(255,255,255,.55)";x.beginPath();x.arc(860,300,150,0,7);x.fill();return c}
function draw(){var src=img||sample(),w=src.naturalWidth||src.width,h=src.naturalHeight||src.height,G=borderGeom(w,h,parseFloat($("bw").value),$("sq").value==="1");cv.width=G.cw;cv.height=G.ch;var x=cv.getContext("2d");x.fillStyle=$("bc").value;x.fillRect(0,0,G.cw,G.ch);x.drawImage(src,G.dx,G.dy);$("dim").textContent="Output: "+G.cw+" × "+G.ch+" px (photo "+w+" × "+h+" px)"}
$("dl").addEventListener("click",function(e){e.preventDefault();var jpg=$("fmt").value==="jpg";cv.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-border."+(jpg?"jpg":"png");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},jpg?"image/jpeg":"image/png",.92)});
$("f").addEventListener("change",function(){var fl=this.files[0];if(!fl)return;name=fl.name.replace(/\.[^.]+$/,"");var r=new FileReader();r.onload=function(){var im=new Image();im.onload=function(){img=im;$("info").textContent=fl.name+" · editing on your device.";draw()};im.onerror=function(){$("info").textContent="This browser cannot open that file. Try a JPG or PNG."};im.src=r.result};r.readAsDataURL(fl)});
document.querySelectorAll("#brd input:not([type=file]),#brd select").forEach(function(i){i.addEventListener("input",draw)});draw()})();
</script>

## How to add a border to a photo

1. Click **Choose a photo**.
2. Drag **Border thickness**. 0 means no border; 25% is a very wide mat.
3. Pick the **border colour**. White and black are classic; a colour taken from the photo looks modern.
4. Set **Make square** to Yes if you want the whole photo inside a square.
5. Click **Download image**.

## What border size should I use?

The border is measured as a share of the photo's shorter side. For a 4000 × 3000 px camera photo:

| Thickness | Border in pixels | Look |
| --- | --- | --- |
| 1% | 30 px | Thin keyline |
| 3% | 90 px | Classic print border |
| 5% | 150 px | Gallery mat |
| 10% | 300 px | Wide mat, good for quotes or signatures |

## How does the square option work?

The tool adds the border first, then pads the shorter direction until width and height match. A 1200 × 800 px photo with a 4% border (32 px) becomes 1264 × 864 px, and the square option pads it to 1264 × 1264 px with the photo centred. Nothing is cropped, so the whole picture shows on a square grid. To change the final pixel size afterwards, use the [image resizer](/resize-image/) or the [Instagram photo resizer](/instagram-photo-resizer/).

## Border ideas

- **White border, JPG:** clean look for prints and portfolio posts.
- **Black border:** makes bright colours and night photos stand out.
- **Thin border plus text:** add a caption with [add text to photo](/add-text-to-photo/) after framing.
- **Rounded frame:** download as PNG, then use [round corners](/round-corners-image/) for a softer card style.

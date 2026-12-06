---
title: 'Add Watermark to Photo: Free Text Watermark, No Upload'
listTitle: Add watermark
description: Add a text watermark to any photo in your browser. Place it in a corner or tile it across the image, set size, colour and opacity, and download. Nothing is uploaded.
category: Tools
type: tool
appCategory: MultimediaApplication
order: 15
answer: "To watermark a photo, choose it above, type your name or website, pick a position (a corner, the centre or tiled across the whole image) and set the size and opacity. 30% to 50% opacity is visible without hiding the photo. Download as JPG or PNG. The photo is edited on your device and never uploaded."
date: 2026-12-06
faq:
- q: How do I add a watermark to a photo for free?
  a: Choose the photo, type the watermark text, pick a position and opacity, and click Download. There is no sign-up and the image never leaves your device.
- q: Where should I put a watermark?
  a: A corner watermark is subtle and easy to crop out. A tiled or centred watermark is much harder to remove, so use it for proofs and previews you send before payment.
- q: What opacity should a watermark be?
  a: Around 30% to 50% is visible on most photos without spoiling them. Go higher on busy images and lower on plain ones, and check the preview on both light and dark areas.
- q: Can a watermark stop people copying my photo?
  a: It deters casual copying and keeps your name attached when the image is shared, but a determined person can still crop or edit it out. Large tiled watermarks and lower-resolution previews give the best protection.
---

<div class="tool" id="wm">
<label>Choose a photo<input id="f" type="file" accept="image/*"></label>
<div class="row"><label>Watermark text<input id="tx" type="text" value="© Your Name"></label><label>Position<select id="pos"><option value="br" selected>Bottom right</option><option value="bl">Bottom left</option><option value="tr">Top right</option><option value="tl">Top left</option><option value="c">Centre</option><option value="tile">Tiled across the photo</option></select></label></div>
<div class="row"><label>Text height (% of photo width)<input id="sz" type="range" min="1" max="25" step="0.5" value="4"></label><label>Opacity (%)<input id="op" type="range" min="5" max="100" step="1" value="45"></label><label>Colour<input id="col" type="color" value="#ffffff"></label><label>Download as<select id="fmt"><option value="jpg" selected>JPG</option><option value="png">PNG</option></select></label></div>
<label style="text-transform:none;letter-spacing:0;font-weight:500;font-size:15px;color:var(--ink)"><input id="sh" type="checkbox" checked style="width:auto;margin-right:8px">Soft shadow (keeps the text readable on light and dark areas)</label>
<p class="info" id="info">Showing a sample image. Choose a photo to watermark your own. Nothing is uploaded.</p>
<canvas id="cv" style="width:100%;height:auto;display:block;margin:12px 0"></canvas>
<p class="info" id="dim"></p>
<a class="btn" id="dl" href="#">Download watermarked photo</a>
</div>
<script>
function wmFontPx(imgW,pct){return Math.max(8,Math.round(imgW*pct/100))}
function wmMargin(w,h){return Math.round(Math.min(w,h)*0.03)}
function wmAnchor(pos,w,h,tw,th,m){var x=pos.indexOf("l")===1||pos==="bl"||pos==="tl"?m:pos==="c"?(w-tw)/2:w-m-tw,y=pos[0]==="t"?m:pos==="c"?(h-th)/2:h-m-th;return{x:Math.round(x),y:Math.round(y)}}
function wmTiles(w,h,tw,th){var sx=tw*1.6,sy=th*4,out=[];for(var y=-h;y<h*2;y+=sy)for(var x=-w;x<w*2;x+=sx)out.push([Math.round(x+((Math.round(y/sy)%2)?sx/2:0)),Math.round(y)]);return out}
(function(){var $=function(id){return document.getElementById(id)},cv=$("cv"),img=null,name="photo";
function sample(){var c=document.createElement("canvas");c.width=1200;c.height=800;var x=c.getContext("2d"),g=x.createLinearGradient(0,0,0,800);g.addColorStop(0,"#5b8fd6");g.addColorStop(.6,"#f0c27b");g.addColorStop(1,"#4b3b2a");x.fillStyle=g;x.fillRect(0,0,1200,800);x.fillStyle="#2f3b2f";x.beginPath();x.moveTo(0,640);x.lineTo(300,420);x.lineTo(560,600);x.lineTo(820,380);x.lineTo(1200,640);x.lineTo(1200,800);x.lineTo(0,800);x.fill();return c}
function draw(){var src=img||sample(),w=src.naturalWidth||src.width,h=src.naturalHeight||src.height,t=$("tx").value||" ",pos=$("pos").value;cv.width=w;cv.height=h;var x=cv.getContext("2d");x.drawImage(src,0,0);
var fp=wmFontPx(w,+$("sz").value);x.font="600 "+fp+"px Inter, Arial, sans-serif";x.textBaseline="top";var tw=x.measureText(t).width,th=fp;x.globalAlpha=+$("op").value/100;x.fillStyle=$("col").value;
if($("sh").checked){x.shadowColor="rgba(0,0,0,.45)";x.shadowBlur=Math.max(2,fp/8);x.shadowOffsetX=x.shadowOffsetY=Math.max(1,fp/20)}
if(pos==="tile"){x.save();x.translate(w/2,h/2);x.rotate(-Math.PI/6);x.translate(-w/2,-h/2);wmTiles(w,h,tw,th).forEach(function(p){x.fillText(t,p[0],p[1])});x.restore()}else{var a=wmAnchor(pos,w,h,tw,th,wmMargin(w,h));x.fillText(t,a.x,a.y)}
x.globalAlpha=1;x.shadowColor="transparent";$("dim").textContent=w+" × "+h+" px · text "+fp+" px high"}
$("dl").addEventListener("click",function(e){e.preventDefault();var png=$("fmt").value==="png";cv.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-watermarked."+(png?"png":"jpg");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},png?"image/png":"image/jpeg",.92)});
$("f").addEventListener("change",function(){var fl=this.files[0];if(!fl)return;name=fl.name.replace(/\.[^.]+$/,"");var rd=new FileReader();rd.onload=function(){var im=new Image();im.onload=function(){img=im;$("info").textContent=fl.name+" · editing on your device.";draw()};im.onerror=function(){$("info").textContent="This browser cannot open that file. Try a JPG or PNG."};im.src=rd.result};rd.readAsDataURL(fl)});
document.querySelectorAll("#wm input:not([type=file]),#wm select").forEach(function(i){i.addEventListener("input",draw)});draw()})();
</script>

## How to add a watermark to a photo

1. Click **Choose a photo** and pick a JPG, PNG or WebP image.
2. Type your **watermark text**, such as your name, studio or website. Type © with Alt+0169 on Windows or Option+G on a Mac, or copy it from the box above.
3. Choose a **position**. Corners are subtle; **Tiled** covers the whole photo.
4. Set the **size** and **opacity** until it looks right in the preview.
5. Click **Download watermarked photo**. Your original file is not changed.

## Which watermark style should I use?

| Use | Position | Size | Opacity |
| --- | --- | --- | --- |
| Social media posts | Bottom corner | 3% to 6% | 40% to 60% |
| Portfolio and website | Bottom corner | 4% to 8% | 30% to 50% |
| Client proofs before payment | Tiled | 6% to 12% | 25% to 40% |
| Product photos for listings | Centre or corner | 8% to 15% | 20% to 35% |
| Documents and ID copies | Tiled, with the purpose, e.g. "Copy for rental only" | 5% to 10% | 30% to 50% |

The size is the text height as a share of the photo width, so the watermark stays in proportion whether the photo is 800 or 6,000 pixels wide.

## Tips for a good watermark

- **White with a soft shadow** reads on almost any photo. Black works on bright, plain backgrounds.
- **Keep it short.** A name or domain is enough; long sentences look cluttered.
- **Tile proofs.** A single corner mark takes seconds to crop out, while a tiled one runs across the subject.
- **Mark ID copies.** When you send a copy of a passport or licence, a tiled line saying who it is for and the date makes it less useful to anyone else.
- **Save a clean original.** Keep the unmarked file for printing and for clients who have paid.

## JPG or PNG?

JPG gives smaller files and suits photos. PNG keeps every pixel exactly and is better for screenshots and graphics with sharp edges. If the file is too large to share, run it through the [image compressor](/compress-image/) or [resize it](/resize-image/) first. To add a caption or heading rather than a faint mark, use [add text to photo](/add-text-to-photo/).

---
title: 'Add Text to Photo: Free Caption Maker, No Upload'
listTitle: Add text to photo
description: Add text to a photo in your browser. Type a caption, pick the font, size, colour and position, add an outline so it stands out, then download. Nothing is uploaded.
category: Tools
type: tool
appCategory: MultimediaApplication
order: 11
answer: "To add text to a photo, choose your image above, type your text, then set the font, size, colour and position (top, middle or bottom). Keep the outline on so light or dark backgrounds don't hide the words, and click Download. Everything happens in your browser, so the photo never leaves your device and the full resolution is kept."
date: 2026-12-04
faq:
- q: How do I put text on a picture for free?
  a: Open the tool on this page, choose a photo, type your words and download the result. There is no sign-up and no watermark, and the photo is edited on your own device.
- q: How do I make text readable on a busy photo?
  a: Use white text with a dark outline, or the reverse, and place it over the plainest part of the image, often the sky or the bottom edge. Larger, bold text also helps.
- q: Can I add more than one line of text?
  a: Yes. Press Enter in the text box to start a new line. Each line is centred and spaced evenly.
- q: Will adding text lower the photo quality?
  a: No, if you download as PNG, which saves every pixel without compression. JPG gives a smaller file with a tiny loss of detail at the quality used here (92).
---

<div class="tool" id="txt">
<label>Choose a photo<input id="f" type="file" accept="image/*"></label>
<label>Your text (press Enter for a new line)<textarea id="t" rows="2">Happy holidays
from all of us</textarea></label>
<div class="row"><label>Font<select id="ff"><option value="Arial, Helvetica, sans-serif">Sans serif</option><option value="Georgia, 'Times New Roman', serif">Serif</option><option value="Impact, 'Arial Black', sans-serif" selected>Bold poster</option><option value="'Courier New', monospace">Typewriter</option></select></label><label>Text size (% of photo width)<input id="s" type="range" min="2" max="20" value="8"></label><label>Position<select id="pos"><option value="top">Top</option><option value="middle">Middle</option><option value="bottom" selected>Bottom</option></select></label></div>
<div class="row"><label>Text colour<input id="c" type="color" value="#ffffff"></label><label>Outline colour<input id="oc" type="color" value="#000000"></label><label>Outline<select id="o"><option value="1" selected>On</option><option value="0">Off</option></select></label><label>Download as<select id="fmt"><option value="png">PNG (best quality)</option><option value="jpg">JPG (smaller file)</option></select></label></div>
<p class="info" id="info">Showing a sample image. Choose a photo to edit your own. Nothing is uploaded.</p>
<canvas id="cv" style="width:100%;height:auto;display:block;border:1px solid var(--line);margin:12px 0"></canvas>
<a class="btn" id="dl" href="#">Download image</a>
</div>
<script>
function textLayout(w,h,sizePct,pos,n){var fontPx=Math.max(8,Math.round(w*sizePct/100)),lh=Math.round(fontPx*1.2),block=lh*n,margin=Math.round(Math.min(w,h)*0.05);var top=pos==="top"?margin:pos==="middle"?Math.round((h-block)/2):h-margin-block;var ys=[];for(var i=0;i<n;i++)ys.push(top+i*lh+Math.round(lh/2));return{fontPx:fontPx,x:Math.round(w/2),ys:ys,lh:lh}}
(function(){var $=function(id){return document.getElementById(id)},cv=$("cv"),img=null,name="photo";
function sample(){var c=document.createElement("canvas");c.width=1200;c.height=800;var x=c.getContext("2d"),g=x.createLinearGradient(0,0,0,800);g.addColorStop(0,"#7fb3d5");g.addColorStop(.6,"#f5cba7");g.addColorStop(1,"#6e2c00");x.fillStyle=g;x.fillRect(0,0,1200,800);x.fillStyle="#1b2631";x.beginPath();x.moveTo(0,620);x.lineTo(300,420);x.lineTo(560,600);x.lineTo(820,380);x.lineTo(1200,640);x.lineTo(1200,800);x.lineTo(0,800);x.fill();return c}
function draw(){var src=img||sample(),w=src.naturalWidth||src.width,h=src.naturalHeight||src.height;cv.width=w;cv.height=h;var x=cv.getContext("2d");x.drawImage(src,0,0);
var lines=$("t").value.split("\n"),L=textLayout(w,h,parseFloat($("s").value),$("pos").value,lines.length);
x.font="700 "+L.fontPx+"px "+$("ff").value;x.textAlign="center";x.textBaseline="middle";x.lineJoin="round";x.fillStyle=$("c").value;x.strokeStyle=$("oc").value;x.lineWidth=Math.max(2,L.fontPx/8);
lines.forEach(function(s,i){if($("o").value==="1")x.strokeText(s,L.x,L.ys[i]);x.fillText(s,L.x,L.ys[i])})}
$("dl").addEventListener("click",function(e){e.preventDefault();var jpg=$("fmt").value==="jpg";cv.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-text."+(jpg?"jpg":"png");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},jpg?"image/jpeg":"image/png",.92)});
$("f").addEventListener("change",function(){var fl=this.files[0];if(!fl)return;name=fl.name.replace(/\.[^.]+$/,"");var r=new FileReader();r.onload=function(){var im=new Image();im.onload=function(){img=im;$("info").textContent=fl.name+" · "+im.naturalWidth+" × "+im.naturalHeight+" px. Editing on your device.";draw()};im.onerror=function(){$("info").textContent="This browser cannot open that file. Try a JPG or PNG."};im.src=r.result};r.readAsDataURL(fl)});
document.querySelectorAll("#txt input:not([type=file]),#txt select,#txt textarea").forEach(function(i){i.addEventListener("input",draw)});draw()})();
</script>

## How to add text to a photo

1. Click **Choose a photo** and pick a JPG, PNG or WebP image.
2. Type your words in the text box. Press Enter to add a second line.
3. Pick a **font**, then drag **Text size** until the caption fits. Size is a percentage of the photo's width, so it looks the same on small and large images.
4. Choose **Top**, **Middle** or **Bottom** for the position.
5. Set the text and outline colours, then click **Download image**.

## Which text colour stands out best?

| Photo background | Text | Outline |
| --- | --- | --- |
| Bright sky, snow, white walls | Black or dark navy | White, or off |
| Night, shadows, dark clothes | White or yellow | Black |
| Busy or mixed colours | White | Black, on |
| Single strong colour | The opposite colour on a colour wheel | Black or white |

The outline is what makes meme-style captions readable on any background. If you turn it off, place the text over a calm, even area.

## PNG or JPG?

Choose **PNG** for sharp text and the best quality, for example on a social post or a printed card. Choose **JPG** when the file has to be small, such as an email attachment or a form upload. If the JPG is still too large, run it through the [image compressor](/compress-image/).

## Tips for captions people can read

- Keep it short: one to six words per line reads well on a phone.
- Leave space from the edges. The tool keeps a margin of about 5% of the photo.
- For holiday cards, try the serif font in white with the outline on.
- Crop first so the text lands where you want it: use the [crop tool](/crop-image/), then come back here.

Want a frame too? After adding text, use [add a border to a photo](/add-border-to-photo/) or [round the corners](/round-corners-image/).

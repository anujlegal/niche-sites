---
title: 'Meme Generator: Add Top and Bottom Text to Any Image'
listTitle: Meme generator
description: "Make a meme from your own picture. Add top and bottom text or a white caption bar, with automatic line breaks, then download. Free, no watermark, no upload."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 20
answer: "To make a meme, choose a picture above, type the top and bottom text, and click Download meme. The text is white with a black outline and wraps to fit the picture by itself. You can switch to a white caption bar above the image instead. There is no watermark, and the picture stays on your device."
date: 2026-12-16
faq:
- q: What font is used for memes?
  a: "The classic look is Impact in capitals, white with a black outline. This tool uses Impact when your device has it, and a similar heavy font when it does not."
- q: Does the meme have a watermark?
  a: "No. The download contains only your picture and your text."
- q: Can I use any picture I find online?
  a: "Not always. Many photos are protected by copyright, so your own photos or images with a licence that allows editing are the safest choice. Ask before you share a photo of someone else."
- q: Why does my text break onto a new line?
  a: "The tool moves words to a new line when they would run past the edge of the picture. Press Enter to choose your own line break, or make the text size smaller."
---

<div class="tool" id="meme">
<label>Choose a picture<input id="f" type="file" accept="image/*"></label>
<label>Style<select id="st"><option value="classic" selected>Classic: text on the picture</option><option value="bar">Caption bar: text above the picture</option></select></label>
<div class="row"><label><span id="tl">Top text</span><textarea id="t1" rows="2">When the photo editor</textarea></label><label id="bw">Bottom text<textarea id="t2" rows="2">never asks you to sign up</textarea></label></div>
<div class="row"><label>Text size<input id="s" type="range" min="3" max="16" step="0.5" value="8"></label><label>Capital letters<select id="cap"><option value="1" selected>On</option><option value="0">Off</option></select></label><label>Text colour<input id="c" type="color" value="#ffffff" style="height:46px;padding:5px"></label><label>Download as<select id="fmt"><option value="jpg" selected>JPG (smaller file)</option><option value="png">PNG (best quality)</option></select></label></div>
<p class="info" id="info" aria-live="polite">Showing a sample picture. Choose your own to start. Nothing is uploaded.</p>
<canvas id="cv" style="width:100%;max-width:640px;height:auto;display:block;margin:12px auto;border:1px solid var(--line)"></canvas>
<a class="btn" id="dl" href="#">Download meme</a>
</div>
<script>
function memeWrap(text,max,measure){var out=[];text.split("\n").forEach(function(par){var line="";par.split(/\s+/).filter(Boolean).forEach(function(w){while(measure(w)>max&&w.length>1){var n=w.length-1;while(n>1&&measure(w.slice(0,n))>max)n--;if(line){out.push(line);line=""}out.push(w.slice(0,n));w=w.slice(n)}var t=line?line+" "+w:w;if(line&&measure(t)>max){out.push(line);line=w}else line=t});if(line)out.push(line)});return out}
(function(){var $=function(i){return document.getElementById(i)},cv=$("cv"),x=cv.getContext("2d"),img=null,name="picture",F="Impact, 'Anton', 'Haettenschweiler', 'Arial Narrow Bold', 'Arial Black', sans-serif";
function sample(){var c=document.createElement("canvas");c.width=1200;c.height=900;var q=c.getContext("2d"),g=q.createLinearGradient(0,0,0,900);g.addColorStop(0,"#5b8def");g.addColorStop(1,"#b8d4ff");q.fillStyle=g;q.fillRect(0,0,1200,900);q.fillStyle="#3f7d4e";q.fillRect(0,690,1200,210);q.fillStyle="#f2b84b";q.beginPath();q.arc(600,470,200,0,7);q.fill();q.fillStyle="#222";q.beginPath();q.arc(530,430,22,0,7);q.arc(670,430,22,0,7);q.fill();q.lineWidth=14;q.lineCap="round";q.strokeStyle="#222";q.beginPath();q.arc(600,480,95,.25,Math.PI-.25);q.stroke();return c}
var smp=sample();
function draw(){var src=img||smp,W=src.naturalWidth||src.width,H=src.naturalHeight||src.height,bar=$("st").value==="bar",px=Math.max(10,Math.round(W*$("s").value/100)),lh=Math.round(px*1.15),pad=Math.round(W*.035),up=function(t){return $("cap").value==="1"?t.toUpperCase():t};
var font=(bar?"700 ":"400 ")+px+"px "+(bar?"Arial, Helvetica, sans-serif":F);x.font=font;var m=function(t){return x.measureText(t).width},max=W-2*pad,a=memeWrap(up($("t1").value),max,m),b=bar?[]:memeWrap(up($("t2").value),max,m),top=bar&&a.length?a.length*lh+2*pad:0;
cv.width=W;cv.height=H+top;if(top){x.fillStyle="#ffffff";x.fillRect(0,0,W,top)}x.drawImage(src,0,top);x.font=font;x.textAlign="center";x.textBaseline="middle";x.lineJoin="round";x.miterLimit=2;x.lineWidth=Math.max(2,px/7);x.strokeStyle="#000000";x.fillStyle=bar?"#111111":$("c").value;
function put(ls,y){ls.forEach(function(t,i){var yy=y+i*lh+lh/2;if(!bar)x.strokeText(t,W/2,yy);x.fillText(t,W/2,yy)})}
put(a,pad);put(b,H-pad-b.length*lh)}
function style(){var bar=$("st").value==="bar";$("tl").textContent=bar?"Caption":"Top text";$("bw").style.display=bar?"none":"";$("s").value=bar?5:8;$("cap").value=bar?"0":"1";$("c").disabled=bar;draw()}
$("st").addEventListener("input",style);["t1","t2","s","cap","c"].forEach(function(i){$(i).addEventListener("input",draw)});
$("f").addEventListener("change",function(){var f=this.files[0];if(!f)return;var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){img=im;name=f.name.replace(/\.[^.]+$/,"");$("info").textContent=f.name+" · "+im.naturalWidth+" × "+im.naturalHeight+" px. Editing on your device.";draw()};im.onerror=function(){URL.revokeObjectURL(u);$("info").textContent="This browser cannot open that file. Try a JPG or PNG."};im.src=u});
$("dl").addEventListener("click",function(e){e.preventDefault();var j=$("fmt").value==="jpg";cv.toBlob(function(b){if(!b)return;var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-meme."+(j?"jpg":"png");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},j?"image/jpeg":"image/png",.92)});
draw()})();
</script>

## How to make a meme

1. Click **Choose a picture** and open a JPG, PNG or WebP image.
2. Pick a style: **Classic** puts text on the picture, **Caption bar** adds a white strip above it.
3. Type your text. Leave a box empty if you only need one line.
4. Drag **Text size** until it fits.
5. Click **Download meme**. The picture keeps its full width and height.

## Classic text or caption bar?

| | Classic | Caption bar |
| --- | --- | --- |
| Where the text goes | Top and bottom of the picture | White strip above the picture |
| Look | White capitals, black outline | Black text in normal case |
| Best for | Short punchlines, reaction faces | Longer set-ups, screenshots, busy photos |
| Covers the photo? | Yes, a little | No |

## How do you write a good meme caption?

- **Set up, then land it.** The top line gives the situation and the bottom line gives the twist.
- **Keep it short.** Aim for two lines or fewer at the top and the bottom, so it can be read at a glance on a phone.
- **Let the picture do the work.** If the face already says "confused", the text does not need to.
- **Use one idea.** Two jokes in one image usually cancel each other out.

## Which pictures work best?

Pick an image with one clear subject in the middle and some empty space at the top and bottom, such as sky, floor or a plain wall. If the subject is too small, trim the edges first with the [crop tool](/crop-image/). Landscape and square pictures leave more room for text than tall ones.

## JPG or PNG for memes?

Use **JPG** for photos you will share in chats and social apps, because the file is smaller. Use **PNG** for screenshots, drawings or anything with sharp lines. If a site says the file is too large, run it through the [image compressor](/compress-image/).

## Before you share a meme

Blur names, number plates or faces of people who did not agree to be in it. The [pixelate tool](/pixelate-image/) does that in the browser too. For ordinary captions with more fonts and positions, use [add text to photo](/add-text-to-photo/). To build a two-panel joke, join the pictures first with the [collage maker](/collage-maker/).

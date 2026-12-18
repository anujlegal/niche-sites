---
title: 'SVG to PNG Converter: Any Size, Transparent Background'
listTitle: SVG to PNG
description: "Convert an SVG file or pasted SVG code to a sharp PNG at any size, from icons to 4x for print. Keep the background transparent or add a color. Runs in your browser."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 30
answer: "To convert SVG to PNG, open the SVG file above or paste its code, set the width you want in pixels and download. Because SVG is a vector format, you can export at any size and it stays sharp. Keep the background transparent for logos and icons, or choose a color. The file is converted in your browser and never uploaded."
date: 2026-12-18
faq:
- q: What size should I export an SVG at?
  a: "Pick the largest size you will display it at, then double it for sharp results on high-density phone and laptop screens. An icon shown at 64 px is best saved at 128 px."
- q: Why is my PNG blank or missing text?
  a: "Some SVGs link to outside images or web fonts. A browser converting the file on its own cannot load those, so they are left out. Convert text to outlines in your design app, or embed the images, and try again."
- q: Does the PNG keep the transparent background?
  a: "Yes, unless you choose a background color. Any part of the SVG with no fill stays transparent in the PNG."
- q: Can I convert PNG back to SVG?
  a: "Not with a simple converter. A PNG is a grid of pixels, so turning it into shapes means tracing it, and the result is only an approximation. Keep the original SVG if you may need other sizes later."
---

<div class="tool" id="svp">
<label>Choose an SVG file<input id="file" type="file" accept=".svg,image/svg+xml"></label>
<label>Or paste SVG code<textarea id="code" rows="5" spellcheck="false" style="width:100%;font-family:monospace;font-size:13px"></textarea></label>
<p class="info" id="info" aria-live="polite">Showing a sample icon. Nothing is uploaded.</p>
<canvas id="view" width="512" height="512" role="img" aria-label="PNG preview" style="width:100%;max-width:360px;height:auto;display:block;margin:12px auto;background:repeating-conic-gradient(#ddd 0 25%,#fff 0 50%) 0 0/16px 16px"></canvas>
<div class="row"><label>Width (px)<input id="w" type="number" value="512" min="1" max="8000" step="1"></label><label>Height (px)<input id="h" type="number" value="512" min="1" max="8000" step="1"></label><label>Quick size<select id="q"><option value="">Choose</option><option value="1">1x original</option><option value="2">2x</option><option value="4">4x</option><option value="w64">64 px wide</option><option value="w256">256 px wide</option><option value="w1024">1024 px wide</option><option value="w2048">2048 px wide</option></select></label></div>
<div class="row"><label>Background<select id="bgm"><option value="none">Transparent</option><option value="color">Solid color</option></select></label><label>Color<input id="bg" type="color" style="height:44px;padding:4px" value="#ffffff"></label><label>Save as<select id="fmt"><option value="png">PNG</option><option value="jpg">JPG</option><option value="webp">WebP</option></select></label></div>
<p><a class="btn" id="dl" href="#">Download</a></p>
</div>
<script>
// intrinsic size of an SVG from its width/height attributes or viewBox; units other than px are converted at 96 dpi
function svgSize(text){var m=String(text).match(/<svg\b[^>]*>/i);if(!m)return null;var tag=m[0],U={px:1,pt:96/72,pc:16,in:96,cm:96/2.54,mm:96/25.4,"":1};
function attr(n){var r=tag.match(new RegExp("\\s"+n+"\\s*=\\s*[\"']([^\"']*)[\"']","i"));return r?r[1].trim():null}
function len(s){var r=s&&s.match(/^([\d.]+)\s*(px|pt|pc|in|cm|mm)?$/i);return r?parseFloat(r[1])*U[(r[2]||"").toLowerCase()]:0}
var vb=(attr("viewBox")||"").split(/[\s,]+/).map(Number),vw=vb.length===4?vb[2]:0,vh=vb.length===4?vb[3]:0,w=len(attr("width")),h=len(attr("height"));
if(!w&&!h){w=vw||300;h=vh||150}else if(!w){w=vw&&vh?h*vw/vh:h}else if(!h){h=vw&&vh?w*vh/vw:w}return{w:w,h:h,ratio:w/h}}
// set width and height on the root tag so every browser draws the SVG at the size asked
function sized(text,w,h){return String(text).replace(/<svg\b[^>]*>/i,function(t){t=t.replace(/\s(width|height)\s*=\s*("[^"]*"|'[^']*')/gi,"");if(!/viewBox/i.test(t)&&sizedVB)t=t.replace(/<svg/i,"<svg viewBox=\"0 0 "+sizedVB.w+" "+sizedVB.h+"\"");if(!/xmlns=/i.test(t))t=t.replace(/<svg/i,"<svg xmlns=\"http://www.w3.org/2000/svg\"");return t.replace(/<svg/i,"<svg width=\""+w+"\" height=\""+h+"\"")})}
var sizedVB=null;
(function(){var $=function(i){return document.getElementById(i)},v=$("view"),src="",nat=null,img=null,name="image",busy=0;
function render(text,w,h,cb){sizedVB=nat;var b=new Blob([sized(text,w,h)],{type:"image/svg+xml"}),u=URL.createObjectURL(b),im=new Image();im.onload=function(){URL.revokeObjectURL(u);cb(im)};im.onerror=function(){URL.revokeObjectURL(u);cb(null)};im.src=u}
function paint(c,im,w,h){c.width=w;c.height=h;var x=c.getContext("2d");if($("bgm").value==="color"||$("fmt").value==="jpg"){x.fillStyle=$("bg").value;x.fillRect(0,0,w,h)}x.drawImage(im,0,0,w,h)}
function draw(){if(!nat)return;var w=+$("w").value||1,h=+$("h").value||1,k=512/Math.max(w,h),id=++busy;render(src,w,h,function(im){if(id!==busy)return;if(!im){$("info").textContent="This SVG could not be drawn. Check the code is a complete <svg> file.";return}img=im;paint(v,im,Math.max(1,Math.round(w*k)),Math.max(1,Math.round(h*k)))})}
function use(text,label){var s=svgSize(text);if(!s){$("info").textContent="No <svg> tag found. Paste the full SVG code or choose an .svg file.";nat=null;return}src=text;nat=s;$("w").value=Math.round(s.w);$("h").value=Math.round(s.h);$("info").textContent=label+" · original size "+Math.round(s.w)+" × "+Math.round(s.h)+" px"+(/<image\b|@import|url\(\s*["']?https?:/i.test(text)?" · this file links to outside images or fonts, which may not appear in the PNG.":"");draw()}
$("w").addEventListener("input",function(){if(nat)$("h").value=Math.max(1,Math.round(this.value/nat.ratio));draw()});
$("h").addEventListener("input",function(){if(nat)$("w").value=Math.max(1,Math.round(this.value*nat.ratio));draw()});
$("q").addEventListener("input",function(){var q=this.value;if(!q||!nat)return;var w=q[0]==="w"?+q.slice(1):Math.round(nat.w*q);$("w").value=Math.min(8000,w);$("h").value=Math.max(1,Math.round($("w").value/nat.ratio));this.value="";draw()});
["bgm","bg","fmt"].forEach(function(i){$(i).addEventListener("input",draw)});
$("code").addEventListener("input",function(){if(this.value.trim()){name="image";use(this.value,"Pasted code")}});
$("file").addEventListener("change",function(){var f=this.files[0];if(!f)return;var r=new FileReader();r.onload=function(){name=f.name.replace(/\.[^.]+$/,"");$("code").value="";use(String(r.result),f.name)};r.readAsText(f)});
$("dl").addEventListener("click",function(e){e.preventDefault();if(!nat)return;var w=+$("w").value||1,h=+$("h").value||1,f=$("fmt").value;render(src,w,h,function(im){if(!im)return;var c=document.createElement("canvas");paint(c,im,w,h);c.toBlob(function(b){if(!b){$("info").textContent="That size is too large for this browser. Try a smaller width.";return}var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-"+w+"x"+h+"."+f;document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},f==="jpg"?"image/jpeg":f==="webp"?"image/webp":"image/png",0.92)})});
use('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#2563eb"/><path d="M18 34l9 9 19-21" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>',"Sample icon")})();
</script>

## How to convert SVG to PNG

1. Click **Choose an SVG file**, or copy the SVG code from your editor, icon library or browser and paste it in the box.
2. Set the **width** in pixels. The height follows automatically so the picture keeps its shape. Use **Quick size** for 2x, 4x or common widths.
3. Leave the background **transparent**, or pick **Solid color**.
4. Choose PNG, JPG or WebP and press **Download**.

## What size PNG do I need?

| Use | Suggested width |
| --- | --- |
| Favicon or small app icon | 64 to 256 px |
| Icon on a website | 2x the size it is shown at |
| Logo in an email signature | 300 to 600 px |
| Logo in a slide or document | 1000 to 2000 px |
| Print at 300 DPI | inches × 300 (a 4 inch logo needs 1200 px) |

For print sizes in centimetres, divide by 2.54 first: a 10 cm logo at 300 DPI needs 10 ÷ 2.54 × 300 = 1181 px. The [change image DPI](/change-image-dpi/) tool can then set the DPI value in the file for your printer.

## SVG vs PNG: what is the difference?

| | SVG | PNG |
| --- | --- | --- |
| Made of | Shapes and paths described in code | A fixed grid of pixels |
| Scaling | Sharp at any size | Blurs when enlarged |
| Transparency | Yes | Yes |
| Best for | Logos, icons, simple illustrations | Sharing anywhere, photos, screenshots |
| Accepted by | Browsers and design apps | Almost every app and website |

Many apps, social networks and document editors still do not accept SVG uploads, which is why a PNG copy is handy. Keep the SVG as your master file, and export a fresh PNG whenever you need a new size.

## Why does my converted image look wrong?

- **Text in the wrong font:** the SVG uses a font installed on your computer or loaded from the web. Convert text to outlines (paths) in your design app before exporting the SVG.
- **Missing pictures:** images linked from another web address do not load during conversion. Embed them in the SVG instead.
- **Tiny or huge result:** some SVGs have no width and height, only a viewBox. The tool reads the viewBox to find the shape, then you choose the pixel size.
- **Black background in the JPG:** JPG cannot be transparent, so the tool fills it with your chosen color (white by default).

Next steps: make the PNG smaller with [compress image](/compress-image/), put it on a colored background with [change PNG background color](/change-png-background-color/), or bundle several images into one file with [image to PDF](/image-to-pdf/).

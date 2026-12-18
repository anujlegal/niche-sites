---
title: 'Change PNG Background Color: Fill a Transparent Background'
listTitle: PNG background color
description: "Put a solid color behind a transparent PNG: white, black, your brand color or any shade. Add padding, save as PNG or JPG. Works in your browser, nothing is uploaded."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 28
answer: "To change the background color of a transparent PNG, open it above, pick a color or type a hex code and download the result. The tool paints the color behind the see-through pixels only, so soft edges and shadows blend into the new color. If the PNG already has a solid background, remove that first, because there is nothing transparent to fill."
date: 2026-12-18
faq:
- q: Why did nothing change when I picked a color?
  a: "Your file has no transparent pixels. Many PNGs, and every JPG, have a solid white or colored background baked in. The tool tells you when it finds no transparency."
- q: Should I save as PNG or JPG?
  a: "JPG makes smaller files and suits photos and product shots for a website or marketplace. PNG keeps sharp edges on logos and text with no blur, and can keep a padding area transparent if you want."
- q: Can I use a white background for product photos?
  a: "Yes. Choose white, then add a little padding so the product does not touch the edge. Check the rules of the marketplace you sell on for the exact size and margin they want."
- q: Does this change the colors of the picture itself?
  a: "No. Fully opaque pixels stay exactly as they were. Only see-through and partly see-through pixels, such as anti-aliased edges and drop shadows, mix with the new color."
---

<div class="tool" id="pbg">
<label>Choose a PNG with a transparent background<input id="file" type="file" accept="image/png,image/webp,image/gif,image/*"></label>
<p class="info" id="info" aria-live="polite">Showing a sample image. Nothing is uploaded.</p>
<canvas id="view" width="600" height="400" role="img" aria-label="Preview with the new background color" style="width:100%;max-width:520px;height:auto;display:block;margin:12px auto;background:repeating-conic-gradient(#ddd 0 25%,#fff 0 50%) 0 0/16px 16px"></canvas>
<div class="row"><label>Background color<input id="col" type="color" style="height:44px;padding:4px" value="#ffffff"></label><label>Hex code<input id="hex" type="text" value="#ffffff" maxlength="7" spellcheck="false"></label><label>Padding around it (%)<input id="pad" type="number" value="0" min="0" max="50" step="1"></label></div>
<p class="swatches" id="sw"></p>
<div class="row"><label>Save as<select id="fmt"><option value="png">PNG</option><option value="jpg">JPG (smaller file)</option></select></label><label>Make it square<select id="sq"><option value="no">No, keep the shape</option><option value="yes">Yes, center it in a square</option></select></label></div>
<p><a class="btn" id="dl" href="#">Download image</a></p>
</div>
<script>
// share of pixels that are not fully opaque (alpha below 255); data is RGBA bytes
function alphaShare(data){var n=0,t=data.length/4;for(var i=3;i<data.length;i+=4)if(data[i]<255)n++;return t?n/t:0}
// output size and where to draw a w x h image with padding (percent of the longer side) and an optional square frame
function frame(w,h,padPct,square){var p=Math.round(Math.max(w,h)*padPct/100),W=w+2*p,H=h+2*p;if(square){var s=Math.max(W,H);return{W:s,H:s,x:(s-w)/2,y:(s-h)/2}}return{W:W,H:H,x:p,y:p}}
function normHex(s){s=String(s).trim().replace(/^#?/,"#");if(/^#[0-9a-f]{3}$/i.test(s))s="#"+s[1]+s[1]+s[2]+s[2]+s[3]+s[3];return/^#[0-9a-f]{6}$/i.test(s)?s.toLowerCase():null}
(function(){var $=function(i){return document.getElementById(i)},v=$("view"),img=null,W=0,H=0,name="image";
["#ffffff","#000000","#f3f4f6","#fde68a","#fecaca","#bfdbfe","#bbf7d0","#2563eb","#dc2626","#16a34a"].forEach(function(c){var b=document.createElement("button");b.type="button";b.title=c;b.setAttribute("aria-label","Use "+c);b.style.cssText="width:34px;height:34px;margin:0 6px 6px 0;border:1px solid #888;border-radius:6px;padding:0;background:"+c;b.addEventListener("click",function(){$("col").value=$("hex").value=c;draw()});$("sw").appendChild(b)});
function paint(c,maxSide){var fr=frame(W,H,+$("pad").value||0,$("sq").value==="yes"),k=maxSide?Math.min(1,maxSide/Math.max(fr.W,fr.H)):1;c.width=Math.round(fr.W*k);c.height=Math.round(fr.H*k);var x=c.getContext("2d");x.fillStyle=$("col").value;x.fillRect(0,0,c.width,c.height);x.imageSmoothingQuality="high";x.drawImage(img,fr.x*k,fr.y*k,W*k,H*k)}
function draw(){if(img)paint(v,1200)}
function load(s,w,h,label){img=s;W=w;H=h;var c=document.createElement("canvas");c.width=w;c.height=h;var x=c.getContext("2d");x.drawImage(s,0,0);var share=0;try{share=alphaShare(x.getImageData(0,0,w,h).data)}catch(e){}
$("info").textContent=label+(share>0?" · "+Math.round(share*100)+"% of the pixels are transparent or partly transparent.":" · This image has no transparent pixels, so the color will only show in any padding you add.");draw()}
$("hex").addEventListener("input",function(){var h=normHex(this.value);if(h){$("col").value=h;draw()}});
$("col").addEventListener("input",function(){$("hex").value=this.value;draw()});
["pad","sq"].forEach(function(i){$(i).addEventListener("input",draw)});
$("file").addEventListener("change",function(){var f=this.files[0];if(!f)return;var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){name=f.name.replace(/\.[^.]+$/,"");load(im,im.naturalWidth,im.naturalHeight,f.name+" · "+im.naturalWidth+" × "+im.naturalHeight+" px");URL.revokeObjectURL(u)};im.onerror=function(){URL.revokeObjectURL(u);$("info").textContent="This browser cannot open that file. Try a PNG or WebP."};im.src=u});
$("dl").addEventListener("click",function(e){e.preventDefault();if(!img)return;var c=document.createElement("canvas"),j=$("fmt").value==="jpg";paint(c,0);c.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-background"+(j?".jpg":".png");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},j?"image/jpeg":"image/png",0.92)});
var s=document.createElement("canvas");s.width=600;s.height=400;var c=s.getContext("2d");c.fillStyle="rgba(0,0,0,.18)";c.beginPath();c.ellipse(300,350,170,22,0,0,7);c.fill();c.fillStyle="#e76f51";c.beginPath();c.moveTo(150,330);c.lineTo(450,330);c.lineTo(410,140);c.lineTo(190,140);c.closePath();c.fill();c.fillStyle="#264653";c.fillRect(250,60,100,90);c.strokeStyle="#264653";c.lineWidth=14;c.beginPath();c.arc(300,140,60,Math.PI,0);c.stroke();load(s,600,400,"Sample shopping bag with a soft shadow")})();
</script>

## How to change the background color of a PNG

1. Click **Choose a PNG** and open an image with a transparent background, such as a logo, a cut-out product or a signature.
2. Pick a color from the swatches, use the color picker, or type a **hex code** like `#1f2937`.
3. Add **padding** if you want space around the image, and choose **Make it square** for profile pictures and marketplace listings.
4. Choose PNG or JPG and press **Download image**.

What you see in the preview box is what you download, at the image's full size. A file wider than 1,200 px is shown smaller in the preview but saved at full size.

## Which background color should I use?

| Where the image is going | Good choice | Save as |
| --- | --- | --- |
| Online shop or marketplace listing | White | JPG |
| Dark mode app or slide | Black or dark grey | PNG |
| Social media post | A brand color | JPG |
| Logo for a printed document | White | PNG |
| Email signature | White or the email background | PNG |
| Profile picture | A soft color that contrasts with your hair and clothes | JPG |

## Why does my PNG still show a white background?

Transparency is stored in the file's alpha channel. If the background was saved as solid white, there is no alpha to fill, and the tool tells you that when you open the file. A JPG can never be transparent, so renaming a JPG to .png does not help.

To check a file, look at the message under the upload button. It shows what share of the pixels are see-through. A logo on a clear background usually shows a large share, and a photo shows 0%.

If your picture is a signature on white paper, our [signature to transparent PNG](/signature-to-transparent-png/) tool removes the paper first. Then bring the result back here to add any color.

## What happens to soft edges and shadows?

Edges that are partly transparent, like anti-aliased lettering, hair or a drop shadow, are blended with the new color in the usual way. That is why a shadow made for a white page still looks natural on light grey, but can look muddy on a strong color. If it does, try a lighter shade.

## Hex codes for common colors

| Color | Hex code |
| --- | --- |
| White | #ffffff |
| Black | #000000 |
| Light grey | #f3f4f6 |
| Charcoal | #1f2937 |
| Navy | #1e3a8a |
| Cream | #fdf6e3 |

Not sure of a brand color? Open your logo in the [image color picker](/image-color-picker/) to read the exact hex code, or put a frame around the result with [add border to photo](/add-border-to-photo/). To turn a PNG into a small JPG without changing the background, use [PNG to JPG](/png-to-jpg/).

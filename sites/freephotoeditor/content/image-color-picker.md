---
title: 'Image Color Picker: Get HEX and RGB Codes From a Photo'
listTitle: Image color picker
description: "Click any spot on a photo to get its HEX, RGB and HSL color codes, copy them in one tap and see the main color palette. Free, in your browser, no upload."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 21
answer: "To pick a color from an image, choose your photo above and click or tap the spot you want. The tool shows the HEX, RGB and HSL codes of that pixel with copy buttons, plus a zoomed view so you can aim. It also finds the six main colors in the picture. The photo stays on your device."
date: 2026-12-16
faq:
- q: How do I get the HEX code from a picture?
  a: "Open the picture in the tool, click the color and press Copy next to HEX. You get a six-digit code with a hash, such as #C0392B, ready for a website or design app."
- q: Why do I get a slightly different code each time I click?
  a: "Photos have noise, shading and compression marks, so neighbouring pixels differ even on a flat wall. Set the sample size to 5 × 5 or 11 × 11 to average them into one steady color."
- q: Can I pick a color from a screenshot?
  a: "Yes. Take the screenshot, save it as PNG and open it here. PNG keeps the exact colors, while a JPG copy can shift them a little around edges."
- q: Will the HEX code match paint or print exactly?
  a: "No. The code describes what is in the file, which depends on the lighting and the camera. Use it as a starting point and check a paint card or a printed proof."
sources:
- title: 'W3C: Understanding Success Criterion 1.4.3, Contrast (updated Nov 2026)'
  url: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- title: 'W3C: Technique G18, contrast ratio formula (updated Sep 2026)'
  url: https://www.w3.org/WAI/WCAG22/Techniques/general/G18
---

<div class="tool" id="pick">
<label>Choose a photo<input id="file" type="file" accept="image/*"></label>
<p class="info" id="info">Showing a sample image. Click or drag on it to pick a color. Nothing is uploaded.</p>
<canvas id="view" tabindex="0" aria-label="Photo, click to pick a color, or use the arrow keys to move one pixel" style="max-width:100%;max-height:560px;height:auto;display:block;border:1px solid var(--line);margin:12px 0;cursor:crosshair;touch-action:pinch-zoom"></canvas>
<div style="display:flex;gap:16px;flex-wrap:wrap;align-items:flex-start"><canvas id="lens" width="132" height="132" aria-hidden="true" style="border:1px solid var(--line)"></canvas><div id="sw" style="width:132px;height:132px;border:1px solid var(--line)"></div>
<div id="codes" aria-live="polite" style="flex:1;min-width:230px"></div></div>
<div class="row"><label>Sample size<select id="sz"><option value="1">1 pixel (exact)</option><option value="3">3 × 3 average</option><option value="5">5 × 5 average</option><option value="11">11 × 11 average</option></select></label></div>
<p style="margin:18px 0 6px;font-weight:700">Main colors in this image</p>
<div id="pal" style="display:flex;gap:8px;flex-wrap:wrap"></div>
</div>
<script>
function toHex(c){return"#"+c.slice(0,3).map(function(v){return("0"+v.toString(16)).slice(-2)}).join("").toUpperCase()}
function toHsl(c){var r=c[0]/255,g=c[1]/255,b=c[2]/255,M=Math.max(r,g,b),m=Math.min(r,g,b),d=M-m,l=(M+m)/2,h=0,s=0;if(d){s=d/(1-Math.abs(2*l-1));h=M===r?((g-b)/d+6)%6:M===g?(b-r)/d+2:(r-g)/d+4;h*=60}return[Math.round(h)%360,Math.round(s*100),Math.round(l*100)]}
function lum(c){var v=c.slice(0,3).map(function(x){x/=255;return x<=0.04045?x/12.92:Math.pow((x+0.055)/1.055,2.4)});return 0.2126*v[0]+0.7152*v[1]+0.0722*v[2]}
function contrast(a,b){var x=lum(a),y=lum(b);return(Math.max(x,y)+0.05)/(Math.min(x,y)+0.05)}
// average colour of a size x size square, weighted by opacity
function sampleAt(d,w,h,x,y,size){var r=(size-1)/2,s=[0,0,0,0],n=0;for(var j=Math.max(0,y-r);j<=Math.min(h-1,y+r);j++)for(var i=Math.max(0,x-r);i<=Math.min(w-1,x+r);i++){var k=(j*w+i)*4,a=d[k+3];s[0]+=d[k]*a;s[1]+=d[k+1]*a;s[2]+=d[k+2]*a;s[3]+=a;n++}var A=s[3]||1;return[Math.round(s[0]/A),Math.round(s[1]/A),Math.round(s[2]/A),Math.round(s[3]/n)]}
// group similar pixels, then keep the biggest groups that look different from each other
function mainColors(d,max){var m={},k,total=0;for(k=0;k<d.length;k+=4){if(d[k+3]<128)continue;var id=(d[k]>>4)<<8|(d[k+1]>>4)<<4|d[k+2]>>4,g=m[id]||(m[id]=[0,0,0,0]);g[0]+=d[k];g[1]+=d[k+1];g[2]+=d[k+2];g[3]++;total++}
var L=Object.keys(m).map(function(q){return m[q]}).sort(function(a,b){return b[3]-a[3]}),out=[];L.forEach(function(g){var c=[g[0]/g[3],g[1]/g[3],g[2]/g[3]],hit=null;out.some(function(o){if(Math.hypot(o.c[0]-c[0],o.c[1]-c[1],o.c[2]-c[2])<48){hit=o;return true}});if(hit)hit.n+=g[3];else if(out.length<40)out.push({c:c,n:g[3]})});
return out.sort(function(a,b){return b.n-a.n}).slice(0,max).map(function(o){return{c:o.c.map(Math.round),share:o.n/total}})}
(function(){var $=function(i){return document.getElementById(i)},view=$("view"),x=view.getContext("2d",{willReadFrequently:true}),data=null,pos=[0,0],down=false;
function copyBtn(txt){var b=document.createElement("button");b.type="button";b.textContent="Copy";b.style.cssText="padding:7px 12px;font-size:13px";b.setAttribute("aria-label","Copy "+txt);b.onclick=function(){function ok(){b.textContent="Copied";setTimeout(function(){b.textContent="Copy"},1200)}function old(){var t=document.createElement("textarea");t.value=txt;document.body.appendChild(t);t.select();document.execCommand("copy");t.remove();ok()}if(navigator.clipboard)navigator.clipboard.writeText(txt).then(ok,old);else old()};return b}
function pick(px,py){if(!data)return;var w=view.width,h=view.height;pos=[Math.max(0,Math.min(w-1,px)),Math.max(0,Math.min(h-1,py))];var c=sampleAt(data.data,w,h,pos[0],pos[1],+$("sz").value),hex=toHex(c),hs=toHsl(c);
$("sw").style.background=c[3]?hex:"transparent";var box=$("codes");box.innerHTML="";
if(!c[3])box.textContent="This spot is fully transparent.";else{[["HEX",hex],["RGB","rgb("+c.slice(0,3).join(", ")+")"],["HSL","hsl("+hs[0]+", "+hs[1]+"%, "+hs[2]+"%)"]].forEach(function(r){var p=document.createElement("p");p.style.cssText="margin:0 0 8px;display:flex;gap:10px;align-items:center";var s=document.createElement("span");s.style.cssText="flex:1";s.innerHTML="<b>"+r[0]+"</b> <span class=val>"+r[1]+"</span>";p.appendChild(s);p.appendChild(copyBtn(r[1]));box.appendChild(p)});
var q=document.createElement("p"),f=function(v){return(Math.floor(v*100)/100).toFixed(2)};q.style.cssText="margin:0;font-size:14px";q.textContent="Contrast with white "+f(contrast(c,[255,255,255]))+":1 · with black "+f(contrast(c,[0,0,0]))+":1"+(c[3]<255?" · "+Math.round(c[3]/2.55)+"% opaque":"");box.appendChild(q)}
var l=$("lens").getContext("2d");l.imageSmoothingEnabled=false;l.clearRect(0,0,132,132);l.drawImage(view,pos[0]-5,pos[1]-5,11,11,0,0,132,132);l.lineWidth=1;l.strokeStyle="#fff";l.strokeRect(59.5,59.5,13,13);l.strokeStyle="#000";l.strokeRect(58.5,58.5,15,15)}
function load(src,w,h){var k=Math.min(1,Math.sqrt(16e6/(w*h)));view.width=Math.max(1,Math.round(w*k));view.height=Math.max(1,Math.round(h*k));x.drawImage(src,0,0,view.width,view.height);data=x.getImageData(0,0,view.width,view.height);
var t=document.createElement("canvas"),z=Math.min(1,160/Math.max(w,h));t.width=Math.max(1,Math.round(w*z));t.height=Math.max(1,Math.round(h*z));var tx=t.getContext("2d");tx.imageSmoothingEnabled=false;tx.drawImage(src,0,0,t.width,t.height);
var pal=$("pal");pal.innerHTML="";mainColors(tx.getImageData(0,0,t.width,t.height).data,6).forEach(function(o){var hex=toHex(o.c),d=document.createElement("div");d.style.cssText="width:104px;font-size:13px";var b=document.createElement("div");b.style.cssText="height:56px;border:1px solid var(--line);background:"+hex;d.appendChild(b);var s=document.createElement("p");s.style.cssText="margin:4px 0";s.textContent=hex+" · "+(o.share<0.01?"<1":Math.round(o.share*100))+"%";d.appendChild(s);d.appendChild(copyBtn(hex));pal.appendChild(d)});
pick(Math.round(view.width*0.45),Math.round(view.height*0.45))}
function ev(e){var r=view.getBoundingClientRect(),b=1;pick(Math.floor((e.clientX-r.left-b)/(r.width-2*b)*view.width),Math.floor((e.clientY-r.top-b)/(r.height-2*b)*view.height))}
view.addEventListener("pointerdown",function(e){down=true;ev(e)});view.addEventListener("pointermove",function(e){if(down)ev(e)});window.addEventListener("pointerup",function(){down=false});window.addEventListener("pointercancel",function(){down=false});
view.addEventListener("keydown",function(e){var d={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];if(d){e.preventDefault();pick(pos[0]+d[0],pos[1]+d[1])}});
$("sz").addEventListener("input",function(){pick(pos[0],pos[1])});
$("file").addEventListener("change",function(){var f=this.files[0];if(!f)return;var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){load(im,im.naturalWidth,im.naturalHeight);URL.revokeObjectURL(u);$("info").textContent=f.name+" · "+im.naturalWidth+" × "+im.naturalHeight+" px. Click or drag on the photo to pick a color. Nothing is uploaded."};im.onerror=function(){URL.revokeObjectURL(u);$("info").textContent="This browser cannot open that file. Try a JPG, PNG or WebP."};im.src=u});
var s=document.createElement("canvas");s.width=900;s.height=560;var c=s.getContext("2d");[["#F4D35E",0,0,900,560],["#2A6F97",0,0,900,300],["#EE964B",520,90,170,170],["#F95738",120,220,300,220],["#0D3B66",0,440,900,120],["#FAF0CA",170,270,80,80]].forEach(function(r){c.fillStyle=r[0];c.fillRect(r[1],r[2],r[3],r[4])});load(s,900,560)})();
</script>

## How to find a color code from an image

1. Click **Choose a photo** and open a JPG, PNG or WebP.
2. **Click or tap** the color. Hold and drag to move around, and watch the zoomed square to aim.
3. Press **Copy** next to HEX, RGB or HSL.

On a computer, click the photo once and use the arrow keys to move one pixel at a time.

## HEX, RGB or HSL: which code do you need?

All three describe the same color. This example is a brick red.

| Code | Example | Where it is used |
| --- | --- | --- |
| HEX | #C0392B | Websites, Canva, most design apps |
| RGB | rgb(192, 57, 43) | Slides, documents, video editors, CSS |
| HSL | hsl(6, 63%, 46%) | Making lighter or darker versions in CSS |

To read a HEX code, split it into pairs. C0 is 192 for red, 39 is 57 for green and 2B is 43 for blue, each on a scale from 0 to 255.

To make a lighter or darker shade, use HSL and change only the last number. hsl(6, 63%, 66%) is the same red, but lighter.

## Which sample size should you choose?

- **1 pixel** for logos, icons and screenshots, where the color is flat.
- **3 × 3 or 5 × 5** for most photos, to smooth out noise.
- **11 × 11** for skin, fabric, sky or walls, where you want the overall shade.

## Can people read text in this color?

The tool also shows the contrast of your color against white and black. The W3C accessibility guidelines ask for at least **4.5:1** for normal text and **3:1** for large text, which means 18 point, or 14 point in bold. Black on white is the maximum, 21:1.

If your brand color scores 3.2:1 on white, keep it for big headings and buttons, and pick a darker shade for body text.

## How the main colors are found

The tool shrinks the photo, groups pixels that look alike and lists the six biggest groups with the share of the picture each one covers. Small accents, such as a red button on a blue shirt, may not make the list, so click those directly.

## What to do next

- Use a picked color as a frame with [add border to photo](/add-border-to-photo/).
- Match a caption to the picture with [add text to photo](/add-text-to-photo/).
- Change the mood of the whole image with [photo filters](/photo-filters/).

---
title: 'Sharpen Photo Online: Fix Slightly Blurry Pictures Free'
listTitle: Sharpen photo
description: "Sharpen a soft or slightly blurry photo with an unsharp mask: set amount, radius and threshold, compare with the original, then download. No upload, no sign-up."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 33
answer: "To sharpen a photo, open it above, start with the Medium preset, and press Show original to compare. Raise Amount for crisper edges, keep Radius small (about 1 px) for fine detail, and add a little Threshold so skin and sky stay smooth. Sharpening makes a slightly soft photo look clearer, but it cannot rescue a badly blurred one."
date: 2026-12-19
faq:
- q: Can sharpening fix a blurry photo?
  a: "It can make a slightly soft photo look clearer by increasing contrast along edges. It cannot bring back detail that was never captured, so a photo with strong motion blur or missed focus will still look blurry, just with harsher edges."
- q: What do amount, radius and threshold mean?
  a: "Amount is how strong the effect is. Radius is how wide the edge halo is, in pixels. Threshold skips areas where neighbouring pixels are already similar, which protects smooth areas such as skin and sky from looking grainy."
- q: Should I sharpen before or after resizing?
  a: "After. Shrinking a photo softens it slightly, so resize first, then sharpen the final size. Large prints usually need a little more sharpening than images for a screen."
- q: Why does my photo look noisy after sharpening?
  a: "Sharpening boosts grain and noise along with real detail. Lower the amount or raise the threshold to about 8 to 15 so flat areas are left alone."
---

<div class="tool" id="shp">
<label>Choose a photo<input id="file" type="file" accept="image/*"></label>
<p class="info" id="info" aria-live="polite">Showing a sample image. Nothing is uploaded.</p>
<canvas id="view" role="img" aria-label="Sharpened preview" style="max-width:100%;max-height:520px;height:auto;display:block;border:1px solid var(--line);margin:12px 0"></canvas>
<p><button type="button" id="cmp" aria-pressed="false">Show original</button></p>
<div class="row"><label>Preset<select id="pre"><option value="">Custom</option><option value="60,0.8,2">Light</option><option value="120,1,3" selected>Medium</option><option value="200,1.2,4">Strong</option><option value="80,2.5,6">Clarity (larger radius)</option></select></label></div>
<div class="row"><label>Amount <span id="va"></span><input id="a" type="range" min="0" max="400" value="120"></label><label>Radius <span id="vr"></span><input id="r" type="range" min="0.5" max="5" step="0.1" value="1"></label><label>Threshold <span id="vt"></span><input id="t" type="range" min="0" max="40" value="3"></label></div>
<div class="row"><label>Download as<select id="fmt"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option></select></label></div>
<a class="btn" id="dl" href="#">Download sharpened photo</a>
</div>
<script>
var SH={
// separable box blur on one channel, repeated 3 times to approximate a Gaussian
box:function(src,w,h,r){var a=new Float32Array(src),b=new Float32Array(a.length),x,y,i,s,n=2*r+1;
for(var pass=0;pass<3;pass++){for(y=0;y<h;y++){s=0;var o=y*w;for(i=-r;i<=r;i++)s+=a[o+Math.min(w-1,Math.max(0,i))];for(x=0;x<w;x++){b[o+x]=s/n;s+=a[o+Math.min(w-1,x+r+1)]-a[o+Math.max(0,x-r)]}}
for(x=0;x<w;x++){s=0;for(i=-r;i<=r;i++)s+=b[Math.min(h-1,Math.max(0,i))*w+x];for(y=0;y<h;y++){a[y*w+x]=s/n;s+=b[Math.min(h-1,y+r+1)*w+x]-b[Math.max(0,y-r)*w+x]}}}return a},
// box radius whose three passes match a Gaussian of the given radius (sigma)
boxR:function(sig){return Math.max(1,Math.round((Math.sqrt(4*sig*sig+1)-1)/2))},
// unsharp mask: add back the difference between the photo and a blurred copy
unsharp:function(d,w,h,o){var r=SH.boxR(o.radius),k=o.amount/100,ch=new Float32Array(w*h);
for(var c=0;c<3;c++){for(var i=0,p=c;i<w*h;i++,p+=4)ch[i]=d[p];var bl=SH.box(ch,w,h,r);for(i=0,p=c;i<w*h;i++,p+=4){var diff=ch[i]-bl[i];if(Math.abs(diff)>o.threshold)d[p]=Math.min(255,Math.max(0,Math.round(ch[i]+k*diff)))}}return d}};
(function(){var $=function(i){return document.getElementById(i)},v=$("view"),x=v.getContext("2d",{willReadFrequently:true}),base=null,name="photo",show=false,wait=0;
function labels(){$("va").textContent=$("a").value+"%";$("vr").textContent=(+$("r").value).toFixed(1)+" px";$("vt").textContent=$("t").value}
function draw(){if(!base)return;labels();var im=new ImageData(new Uint8ClampedArray(base.data),v.width,v.height);if(!show)SH.unsharp(im.data,v.width,v.height,{amount:+$("a").value,radius:+$("r").value,threshold:+$("t").value});x.putImageData(im,0,0)}
function later(){if(!wait)wait=requestAnimationFrame(function(){wait=0;draw()})}
function load(s,w,h){var k=Math.min(1,Math.sqrt(12e6/(w*h)));v.width=Math.max(1,Math.round(w*k));v.height=Math.max(1,Math.round(h*k));x.fillStyle="#fff";x.fillRect(0,0,v.width,v.height);x.drawImage(s,0,0,v.width,v.height);base=x.getImageData(0,0,v.width,v.height);orig(false);return k}
function orig(on){show=on;$("cmp").textContent=on?"Show sharpened":"Show original";$("cmp").setAttribute("aria-pressed",on);draw()}
$("cmp").addEventListener("click",function(){orig(!show)});
$("pre").addEventListener("input",function(){if(!this.value)return;var p=this.value.split(",");$("a").value=p[0];$("r").value=p[1];$("t").value=p[2];if(show)orig(false);later()});
["a","r","t"].forEach(function(i){$(i).addEventListener("input",function(){$("pre").value="";if(show)orig(false);labels();later()})});
$("file").addEventListener("change",function(){var f=this.files[0];if(!f)return;var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){name=f.name.replace(/\.[^.]+$/,"");var k=load(im,im.naturalWidth,im.naturalHeight);URL.revokeObjectURL(u);$("info").textContent=f.name+" · "+im.naturalWidth+" × "+im.naturalHeight+" px"+(k<1?", reduced to "+v.width+" × "+v.height+" px":"")+". Edited on your device."};im.onerror=function(){URL.revokeObjectURL(u);$("info").textContent="This browser cannot open that file. Try a JPG, PNG or WebP."};im.src=u});
$("dl").addEventListener("click",function(e){e.preventDefault();if(show)orig(false);else draw();var f=$("fmt").value;v.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-sharpened."+(f==="image/png"?"png":"jpg");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},f,0.92)});
// soft sample picture so the effect is visible straight away
var s=document.createElement("canvas");s.width=900;s.height=560;var c=s.getContext("2d");c.fillStyle="#dfe9f2";c.fillRect(0,0,900,560);c.fillStyle="#8a5a3c";c.fillRect(120,200,300,260);c.fillStyle="#c0392b";c.beginPath();c.moveTo(100,205);c.lineTo(270,90);c.lineTo(440,205);c.fill();c.fillStyle="#f6f1e4";for(var i=0;i<3;i++)c.fillRect(150+i*90,250,60,60);c.strokeStyle="#2c3e50";c.lineWidth=3;for(i=0;i<14;i++){c.beginPath();c.moveTo(520+i*24,140);c.lineTo(520+i*24,460);c.stroke()}c.fillStyle="#2c3e50";c.font="bold 54px sans-serif";c.fillText("SHARP",560,520);
var soft=document.createElement("canvas");soft.width=900;soft.height=560;var sc=soft.getContext("2d");sc.filter="blur(1.6px)";sc.drawImage(s,0,0);load(sc.filter==="blur(1.6px)"?soft:s,900,560)})();
</script>

## How to sharpen a photo

1. Press **Choose a photo** and open a JPG, PNG or WebP.
2. Start with the **Medium** preset.
3. Press **Show original** a few times to compare. Zoom in on eyes, text or edges.
4. Adjust **Amount**, **Radius** and **Threshold** until edges look crisp but not outlined.
5. Choose JPG or PNG and press **Download sharpened photo**.

## What settings should I use?

| Photo | Amount | Radius | Threshold |
| --- | --- | --- | --- |
| Portrait | 60 to 100% | 0.8 to 1 px | 6 to 12 |
| Landscape or architecture | 120 to 200% | 0.8 to 1.2 px | 2 to 4 |
| Product or text | 150 to 250% | 0.6 to 1 px | 0 to 3 |
| Large print | 150 to 300% | 1.5 to 2.5 px | 3 to 6 |
| Local contrast ("clarity") | 50 to 100% | 2.5 to 5 px | 4 to 8 |

These are starting points. Always judge by eye at 100% size, because the same settings look stronger on a small preview.

## How does an unsharp mask work?

Despite the name, an unsharp mask sharpens. The tool makes a blurred copy of the photo, subtracts it from the original to find the edges, then adds those edges back on top:

**sharpened = original + amount × (original − blurred)**

Take a pixel with brightness 120 next to a darker edge, where the blurred copy reads 100. The difference is 20. With Amount at 150%, the pixel becomes 120 + 1.5 × 20 = 150, so the light side of the edge gets lighter and the dark side gets darker. If the difference is smaller than the Threshold, the pixel is left alone, which keeps smooth areas clean.

Radius sets how blurred the copy is. A small radius picks out fine texture such as hair and fabric. A large radius brightens broad areas next to dark ones and gives the punchier "clarity" look.

## Tips to avoid over-sharpening

- **Watch for halos.** A bright outline along dark edges, such as a skyline, means Amount or Radius is too high.
- **Sharpen last.** [Resize](/resize-image/) and [crop](/crop-image/) first, then sharpen the final size.
- **Go easy on faces.** Raise Threshold so skin pores and noise are not boosted.
- **Save as PNG** for screenshots, text or graphics, and JPG for photos.

Want other changes too? [Photo filters](/photo-filters/) handle brightness, contrast and saturation, and [compress image](/compress-image/) makes the result smaller for email.

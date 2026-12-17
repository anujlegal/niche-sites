---
title: 'Circle Crop Image: Make a Round Profile Picture Free'
listTitle: Circle crop
description: "Crop any photo into a circle for a profile picture, logo or slide. Drag to position, zoom, add a colored ring and save a transparent PNG. No upload needed."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 26
answer: "To crop an image into a circle, open it above, drag the photo so the face sits in the middle and zoom until it fills the ring. Download it as a PNG to keep the corners transparent. For social networks, which cut the circle themselves, pick the square option and use the ring only as a guide."
date: 2026-12-17
faq:
- q: Why does my circle picture have white or black corners?
  a: "It was saved as a JPG, or opened in an app that cannot show transparency. Every image file is a rectangle, so the corners must be transparent to look round. Choose PNG here."
- q: Do I need to upload a round picture to Instagram or LinkedIn?
  a: "No. Upload the square version and the site shows it as a circle. A PNG with transparent corners can end up with solid corners after the site converts it."
- q: What size should a profile picture be?
  a: "A square of 800 × 800 pixels covers the sizes in the table below, and sites shrink it as needed. Avoid enlarging a tiny photo, because it will look soft."
- q: How do I crop a logo into a circle without cutting it?
  a: "Zoom out until the whole logo fits inside the ring, then choose a background color that matches the logo. The empty space is filled with that color."
sources:
- title: 'Sprout Social: Social media image sizes guide (updated 3 Dec 2026)'
  url: https://sproutsocial.com/insights/social-media-image-sizes-guide/
---

<div class="tool" id="circ">
<label>Choose a photo<input id="file" type="file" accept="image/*"></label>
<p class="info" id="info" aria-live="polite">Showing a sample image. Drag it to move it. Nothing is uploaded.</p>
<canvas id="view" width="800" height="800" tabindex="0" role="img" aria-label="Circle crop preview. Drag to move the photo, or use the arrow keys, plus and minus" style="width:100%;max-width:440px;height:auto;display:block;margin:12px auto;cursor:grab;touch-action:none;background:repeating-conic-gradient(#ddd 0 25%,#fff 0 50%) 0 0/16px 16px"></canvas>
<label>Zoom<input id="z" type="range" min="50" max="400" value="100"></label>
<div class="row"><label>Save as<select id="fmt"><option value="png">Circle, transparent PNG</option><option value="jpg">Circle on a color, JPG</option><option value="sq">Square for social media, JPG</option></select></label><label>Size<select id="size"><option value="320">320 × 320 px</option><option value="400">400 × 400 px</option><option value="800" selected>800 × 800 px</option><option value="1080">1080 × 1080 px</option></select></label></div>
<div class="row"><label>Ring width (%)<input id="rw" type="range" min="0" max="12" step="0.5" value="0"></label><label>Ring color<input id="rc" type="color" style="height:44px;padding:4px" value="#2563eb"></label><label>Background color<input id="bg" type="color" style="height:44px;padding:4px" value="#ffffff"></label></div>
<p><a class="btn" id="dl" href="#">Download picture</a> <button type="button" id="rs">Reset position</button></p>
</div>
<script>
// where to draw a w x h photo in a size x size frame; zoom 1 covers the frame, cx and cy are the photo point (0 to 1) at the center
function place(w,h,size,zoom,cx,cy){var k=size/Math.min(w,h)*zoom;return{x:size/2-cx*w*k,y:size/2-cy*h*k,w:w*k,h:h*k,k:k}}
// keep the frame covered when the photo is big enough, otherwise let it move inside the frame
function clampC(len,min,zoom,c){var half=min/zoom/2/len,lo=Math.min(half,1-half),hi=Math.max(half,1-half);return Math.min(hi,Math.max(lo,c))}
(function(){var $=function(i){return document.getElementById(i)},v=$("view"),img=null,W=0,H=0,cx=0.5,cy=0.5,name="photo",pts={},pinch=0;
function paint(c,size,mode,guide){var x=c.getContext("2d"),p=place(W,H,size,$("z").value/100,cx,cy),rw=size*$("rw").value/100,R=size/2;x.clearRect(0,0,size,size);x.imageSmoothingQuality="high";
function photo(){x.fillStyle=$("bg").value;x.fillRect(0,0,size,size);x.drawImage(img,p.x,p.y,p.w,p.h)}
if(mode==="sq")photo();else{if(mode==="jpg"){x.fillStyle=$("bg").value;x.fillRect(0,0,size,size)}x.save();x.beginPath();x.arc(R,R,R,0,7);x.clip();photo();x.restore()}
if(rw>0){x.strokeStyle=$("rc").value;x.lineWidth=rw;x.beginPath();x.arc(R,R,R-rw/2,0,7);x.stroke()}
if(guide&&mode==="sq"){x.save();x.fillStyle="rgba(0,0,0,.45)";x.beginPath();x.rect(0,0,size,size);x.arc(R,R,R,0,7,true);x.fill();x.restore()}return p}
function draw(){cx=clampC(W,Math.min(W,H),$("z").value/100,cx);cy=clampC(H,Math.min(W,H),$("z").value/100,cy);var p=paint(v,800,$("fmt").value,true),out=+$("size").value,real=p.k*out/800;$("dl").dataset.up=real>1.02?"1":"";
$("note").textContent=real>1.02?"At this zoom and size the photo is being enlarged "+real.toFixed(1)+" times, so it may look soft. Zoom out or choose a smaller size.":""}
function move(dx,dy){var p=place(W,H,800,$("z").value/100,cx,cy);cx-=dx/p.w;cy-=dy/p.h;draw()}
function zoom(f){$("z").value=Math.min(400,Math.max(50,$("z").value*f));draw()}
function load(s,w,h){img=s;W=w;H=h;cx=cy=0.5;$("z").value=100;draw()}
v.addEventListener("pointerdown",function(e){try{v.setPointerCapture(e.pointerId)}catch(q){}pts[e.pointerId]=[e.clientX,e.clientY];pinch=0;v.style.cursor="grabbing"});
v.addEventListener("pointermove",function(e){var o=pts[e.pointerId];if(!o)return;var s=800/v.getBoundingClientRect().width,n=Object.keys(pts).length;pts[e.pointerId]=[e.clientX,e.clientY];move((e.clientX-o[0])*s/n,(e.clientY-o[1])*s/n);if(n===2){var a=Object.keys(pts).map(function(k){return pts[k]}),d=Math.hypot(a[0][0]-a[1][0],a[0][1]-a[1][1]);if(pinch)zoom(d/pinch);pinch=d}});
["pointerup","pointercancel"].forEach(function(t){v.addEventListener(t,function(e){delete pts[e.pointerId];pinch=0;v.style.cursor="grab"})});
v.addEventListener("wheel",function(e){e.preventDefault();zoom(e.deltaY<0?1.06:1/1.06)},{passive:false});
v.addEventListener("keydown",function(e){var k={ArrowLeft:[-8,0],ArrowRight:[8,0],ArrowUp:[0,-8],ArrowDown:[0,8]}[e.key];if(k){e.preventDefault();move(k[0],k[1])}else if(e.key==="+"||e.key==="=")zoom(1.05);else if(e.key==="-")zoom(1/1.05)});
var nt=document.createElement("p");nt.className="info";nt.id="note";$("dl").parentNode.before(nt);
["z","fmt","size","rw","rc","bg"].forEach(function(i){$(i).addEventListener("input",draw)});$("rs").addEventListener("click",function(){cx=cy=0.5;$("z").value=100;draw()});
$("file").addEventListener("change",function(){var f=this.files[0];if(!f)return;var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){name=f.name.replace(/\.[^.]+$/,"");$("info").textContent=f.name+" · "+im.naturalWidth+" × "+im.naturalHeight+" px. Drag to move, pinch or scroll to zoom.";load(im,im.naturalWidth,im.naturalHeight);URL.revokeObjectURL(u)};im.onerror=function(){URL.revokeObjectURL(u);$("info").textContent="This browser cannot open that file. Try a JPG, PNG or WebP."};im.src=u});
$("dl").addEventListener("click",function(e){e.preventDefault();var m=$("fmt").value,s=+$("size").value,c=document.createElement("canvas");c.width=c.height=s;paint(c,s,m,false);c.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+(m==="sq"?"-square-":"-circle-")+s+(m==="png"?".png":".jpg");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},m==="png"?"image/png":"image/jpeg",0.92)});
var s=document.createElement("canvas");s.width=1200;s.height=900;var c=s.getContext("2d"),g=c.createLinearGradient(0,0,0,900);g.addColorStop(0,"#9ad0ec");g.addColorStop(1,"#fbe3c0");c.fillStyle=g;c.fillRect(0,0,1200,900);c.fillStyle="#e76f51";c.beginPath();c.arc(600,960,330,0,7);c.fill();c.fillStyle="#f2c9a1";c.beginPath();c.arc(600,430,180,0,7);c.fill();c.fillStyle="#4a2c20";c.beginPath();c.arc(600,390,195,Math.PI,0);c.fill();c.beginPath();c.arc(535,450,16,0,7);c.arc(665,450,16,0,7);c.fill();c.strokeStyle="#4a2c20";c.lineWidth=12;c.lineCap="round";c.beginPath();c.arc(600,490,60,0.4,Math.PI-0.4);c.stroke();load(s,1200,900)})();
</script>

## How to crop a photo into a circle

1. Click **Choose a photo** and open a JPG, PNG or WebP.
2. **Drag** the photo until the subject is centered. On a phone, pinch to zoom. On a computer, scroll over the picture or use the slider.
3. Pick how to save it, then choose a size.
4. Press **Download picture**.

With a keyboard, select the preview and use the arrow keys to move the photo and + or - to zoom.

## Circle or square: which file do you need?

| Where it is going | Save as |
| --- | --- |
| Website, slide, CV, email signature | Circle, transparent PNG |
| A page with a known background color | Circle on a color, JPG |
| Instagram, Facebook, LinkedIn, X, YouTube, TikTok | Square for social media, JPG |

The square option darkens the corners in the preview so you can see what the app will hide. The downloaded file does not have the dark corners.

## Profile picture sizes for social media

Sizes listed by Sprout Social in December 2026:

| Network | Profile photo |
| --- | --- |
| Instagram | 320 × 320 px |
| Facebook | 320 × 320 px |
| LinkedIn | 400 × 400 px |
| X | 400 × 400 px |
| YouTube | 800 × 800 px |
| TikTok | 200 × 200 px |

Networks change these from time to time. An 800 px square is a safe single file to keep.

## Tips for a good round profile picture

- **Leave space above the head.** A circle cuts the corners, so hair and shoulders go first.
- **Fill about two thirds of the circle with the face.** It still reads well when the picture shrinks next to a comment.
- **Use a plain background** or a ring in your brand color to stand out in a busy feed.
- **Keep text out.** Letters near the edge get cut off.

## How is this different from rounding the corners?

A circle crop always makes a square file with one round picture inside. [Round corners](/round-corners-image/) keeps the full rectangle and softens its edges, which suits screenshots and cards. For a straight crop, use [crop image](/crop-image/), and for posts and stories try the [Instagram photo resizer](/instagram-photo-resizer/).

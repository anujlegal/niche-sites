---
title: 'Photo Collage Maker: Combine 2 to 4 Photos Free'
listTitle: Collage maker
description: "Make a photo collage from 2, 3 or 4 pictures in your browser. Pick a layout, drag photos into place, set the gap and download. Free, nothing uploaded."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 19
answer: "To make a collage, choose 2, 3 or 4 photos above, pick a layout and a shape such as square or story, then drag each photo to show the part you want. Set the gap, corners and background colour, and click Download collage. It all runs in your browser, so your photos are not uploaded and there is no watermark."
date: 2026-12-16
faq:
- q: How do I put two photos side by side?
  a: "Choose both photos, keep the layout on Side by side and pick the Landscape or Square shape. Drag each photo to frame it, then download."
- q: Is there a watermark on the collage?
  a: "No. The file you download contains only your photos, the gap and the background colour you chose."
- q: What size is the finished collage?
  a: "Square is 2160 × 2160 px, portrait 2160 × 2700 px, landscape 2400 × 1600 px and story 1080 × 1920 px."
- q: Can I use more than four photos?
  a: "Not in one go. You can make two collages and then combine those two images in a third one, though each photo gets smaller every time."
---

<div class="tool" id="col">
<label>Choose 2 to 4 photos<input id="f" type="file" accept="image/*" multiple></label>
<div class="row"><label>Layout<select id="lay"></select></label><label>Shape<select id="sh"><option value="2160x2160" selected>Square (1:1)</option><option value="2160x2700">Portrait (4:5)</option><option value="2400x1600">Landscape (3:2)</option><option value="1080x1920">Story (9:16)</option></select></label><label>Download as<select id="fmt"><option value="jpg" selected>JPG (smaller file)</option><option value="png">PNG (best quality)</option></select></label></div>
<div class="row"><label>Gap<input id="gap" type="range" min="0" max="8" step="0.5" value="1.5"></label><label>Rounded corners<input id="rad" type="range" min="0" max="20" value="0"></label><label>Background<input id="bg" type="color" value="#ffffff" style="height:46px;padding:5px"></label></div>
<p class="info" id="info" aria-live="polite">Showing sample images. Choose your own photos to start. Nothing is uploaded.</p>
<canvas id="cv" style="width:100%;max-width:560px;height:auto;display:block;margin:12px auto;border:1px solid var(--line);cursor:grab;touch-action:none"></canvas>
<p><button type="button" id="swap">Change photo order</button> <button type="button" id="clear">Start again</button></p>
<a class="btn" id="dl" href="#">Download collage</a>
</div>
<script>
var LAYOUTS={2:[["Side by side",[[0,0,1,1],[1,0,1,1]],2,1],["One above the other",[[0,0,1,1],[0,1,1,1]],1,2]],
3:[["Big left, two right",[[0,0,1,2],[1,0,1,1],[1,1,1,1]],2,2],["Big top, two below",[[0,0,2,1],[0,1,1,1],[1,1,1,1]],2,2],["Three columns",[[0,0,1,1],[1,0,1,1],[2,0,1,1]],3,1],["Three rows",[[0,0,1,1],[0,1,1,1],[0,2,1,1]],1,3]],
4:[["2 × 2 grid",[[0,0,1,1],[1,0,1,1],[0,1,1,1],[1,1,1,1]],2,2],["Big top, three below",[[0,0,3,2],[0,2,1,1],[1,2,1,1],[2,2,1,1]],3,3],["Big left, three right",[[0,0,2,3],[2,0,1,1],[2,1,1,1],[2,2,1,1]],3,3],["Four columns",[[0,0,1,1],[1,0,1,1],[2,0,1,1],[3,0,1,1]],4,1]]};
function colCells(L,W,H,g){var cw=(W-g*(L[2]+1))/L[2],ch=(H-g*(L[3]+1))/L[3];return L[1].map(function(c){return{x:g+c[0]*(cw+g),y:g+c[1]*(ch+g),w:c[2]*cw+(c[2]-1)*g,h:c[3]*ch+(c[3]-1)*g}})}
function coverRect(iw,ih,cell,px,py){var k=Math.max(cell.w/iw,cell.h/ih),sw=cell.w/k,sh=cell.h/k;return{sx:(iw-sw)*px,sy:(ih-sh)*py,sw:sw,sh:sh,k:k}}
(function(){var $=function(i){return document.getElementById(i)},cv=$("cv"),x=cv.getContext("2d"),pics=[],mine=false,cells=[],drag=null;
function sample(a,b,c){var s=document.createElement("canvas");s.width=1200;s.height=900;var q=s.getContext("2d"),g=q.createLinearGradient(0,0,0,900);g.addColorStop(0,a);g.addColorStop(1,b);q.fillStyle=g;q.fillRect(0,0,1200,900);q.fillStyle="rgba(255,255,255,.85)";q.beginPath();q.arc(850,260,90,0,7);q.fill();q.fillStyle=c;q.beginPath();q.moveTo(0,700);q.lineTo(340,400);q.lineTo(620,660);q.lineTo(860,470);q.lineTo(1200,720);q.lineTo(1200,900);q.lineTo(0,900);q.fill();return{im:s,w:1200,h:900,px:.5,py:.5}}
function samples(){mine=false;pics=[sample("#6fa8dc","#f6d5b0","#274060"),sample("#f4a261","#ffe8cc","#7f4f24"),sample("#95d5b2","#eafaf1","#1b4332")]}
function layouts(){$("lay").innerHTML=(LAYOUTS[pics.length]||LAYOUTS[2]).map(function(l,i){return"<option value="+i+">"+l[0]+"</option>"}).join("")}
function draw(){var d=$("sh").value.split("x").map(Number),W=d[0],H=d[1],m=Math.min(W,H),g=Math.round(m*$("gap").value/100);if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}
x.fillStyle=$("bg").value;x.fillRect(0,0,W,H);x.imageSmoothingQuality="high";cells=colCells((LAYOUTS[pics.length]||LAYOUTS[2])[+$("lay").value||0],W,H,g);
cells.forEach(function(c,i){var p=pics[i];if(!p){x.fillStyle="#d9dee5";x.fillRect(c.x,c.y,c.w,c.h);return}var r=coverRect(p.w,p.h,c,p.px,p.py),rad=Math.min(c.w,c.h)*$("rad").value/100;
x.save();x.beginPath();x.moveTo(c.x+rad,c.y);x.arcTo(c.x+c.w,c.y,c.x+c.w,c.y+c.h,rad);x.arcTo(c.x+c.w,c.y+c.h,c.x,c.y+c.h,rad);x.arcTo(c.x,c.y+c.h,c.x,c.y,rad);x.arcTo(c.x,c.y,c.x+c.w,c.y,rad);x.closePath();x.clip();x.drawImage(p.im,r.sx,r.sy,r.sw,r.sh,c.x,c.y,c.w,c.h);x.restore()})}
function at(e){var b=cv.getBoundingClientRect();return{x:(e.clientX-b.left)*cv.width/b.width,y:(e.clientY-b.top)*cv.height/b.height}}
cv.addEventListener("pointerdown",function(e){var p=at(e);cells.forEach(function(c,i){if(pics[i]&&p.x>=c.x&&p.x<=c.x+c.w&&p.y>=c.y&&p.y<=c.y+c.h)drag={i:i,p:p,px:pics[i].px,py:pics[i].py}});if(drag){cv.setPointerCapture(e.pointerId);cv.style.cursor="grabbing"}});
cv.addEventListener("pointermove",function(e){if(!drag)return;var p=at(e),q=pics[drag.i],c=cells[drag.i],r=coverRect(q.w,q.h,c,0,0),fx=(q.w-r.sw)*r.k,fy=(q.h-r.sh)*r.k,cl=function(v){return Math.max(0,Math.min(1,v))};if(fx>.5)q.px=cl(drag.px-(p.x-drag.p.x)/fx);if(fy>.5)q.py=cl(drag.py-(p.y-drag.p.y)/fy);draw()});
["pointerup","pointercancel"].forEach(function(n){cv.addEventListener(n,function(){drag=null;cv.style.cursor="grab"})});
$("f").addEventListener("change",function(){var fs=[].slice.call(this.files),inp=this;if(!fs.length)return;if(!mine){pics=[];mine=true}var room=4-pics.length,extra=fs.length>room,bad=[];fs=fs.slice(0,room);
Promise.all(fs.map(function(f){return new Promise(function(ok){var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){ok({im:im,w:im.naturalWidth,h:im.naturalHeight,px:.5,py:.5})};im.onerror=function(){bad.push(f.name);URL.revokeObjectURL(u);ok(null)};im.src=u})})).then(function(r){pics=pics.concat(r.filter(Boolean));inp.value="";var n=pics.length;
$("info").textContent=(n===0?"No photos added yet.":n===1?"1 photo added. Choose at least one more.":n+" photos added. Drag a photo in the collage to move it.")+(extra?" Only the first four are used.":"")+(bad.length?" This browser cannot open: "+bad.join(", ")+".":"");if(!n)samples();layouts();draw()})});
$("swap").addEventListener("click",function(){pics.push(pics.shift());draw()});
$("clear").addEventListener("click",function(){samples();layouts();draw();$("info").textContent="Showing sample images. Choose your own photos to start. Nothing is uploaded."});
["lay","sh","gap","rad","bg"].forEach(function(i){$(i).addEventListener("input",draw)});
$("dl").addEventListener("click",function(e){e.preventDefault();var j=$("fmt").value==="jpg";cv.toBlob(function(b){if(!b)return;var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="collage."+(j?"jpg":"png");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},j?"image/jpeg":"image/png",.92)});
samples();layouts();draw()})();
</script>

## How to make a photo collage

1. Click **Choose 2 to 4 photos**. You can pick them all at once or add more one at a time.
2. Choose a **layout**. The options change with the number of photos.
3. Pick the **shape** that fits where the collage is going.
4. **Drag a photo** inside the collage to show the part you want. Use **Change photo order** to move photos to other spaces.
5. Set the **gap**, **corners** and **background**, then click **Download collage**.

## Which layouts can you choose?

| Photos | Layouts |
| --- | --- |
| 2 | Side by side, one above the other |
| 3 | Big left with two right, big top with two below, three columns, three rows |
| 4 | 2 × 2 grid, big top with three below, big left with three right, four columns |

## Which shape should you pick?

| Shape | Size | Good for |
| --- | --- | --- |
| Square (1:1) | 2160 × 2160 px | Feed posts, profile grids, square prints |
| Portrait (4:5) | 2160 × 2700 px | Tall feed posts, 8 × 10 inch prints |
| Landscape (3:2) | 2400 × 1600 px | 6 × 4 inch prints, email, slides |
| Story (9:16) | 1080 × 1920 px | Phone wallpapers and vertical stories |

At 300 dots per inch, the landscape size is enough for an 8 × 5.3 inch print.

## How to make a before and after picture

Choose the "before" photo first and the "after" photo second, then use **Side by side**. Photos taken from the same spot and in similar light look best. For tall subjects such as a room or an outfit, the portrait shape leaves more height. To label each half, download the collage and open it in [add text to photo](/add-text-to-photo/).

## Tips for a collage that looks tidy

- **Mix distances.** One wide shot and two close-ups work better than three similar photos.
- **Give the best photo the big space.** Use a layout with one large cell.
- **Keep colours close.** If one photo is much darker or warmer, adjust it first with [photo filters](/photo-filters/).
- **Use a small gap.** The default of 1.5% reads as a clean white line. Set it to 0 for a seamless look.

## Why is part of my photo cut off?

Each photo fills its space completely, so anything outside that shape is hidden. Drag the photo to choose what shows, or switch to a layout whose spaces are closer to the photo's own shape. If you need the whole picture with a frame around it, use [add border to photo](/add-border-to-photo/). To trim a photo before you start, use the [crop tool](/crop-image/).

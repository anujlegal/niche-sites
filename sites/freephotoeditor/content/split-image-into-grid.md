---
title: 'Split Image Into Grid: Cut a Photo Into Tiles for Instagram'
listTitle: Split image into grid
description: "Cut one picture into a grid of 2 to 25 tiles for an Instagram profile, a carousel or a print. Choose rows, columns and tile shape, then download every piece. No upload."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 29
answer: "To split an image into a grid, open it above, choose the number of rows and columns and the tile shape, then download the tiles. For a profile grid that shows the picture whole, post the tiles in reverse: the last tile (bottom right) first and tile 1 (top left) last, because the newest post appears top left. Each tile is numbered in posting order."
date: 2026-12-18
faq:
- q: In what order do I post grid tiles on Instagram?
  a: "Start with the bottom-right tile and work backwards to the top-left one. The profile grid shows the newest post first, in the top-left corner, so posting in reverse puts every piece in its place. The file names here include the posting order."
- q: Why does my grid not line up on my profile?
  a: "The grid only lines up if you post a multiple of three tiles in a row with nothing in between, and if the app shows tiles in the same shape you cut. If your profile thumbnails are taller than square, choose that shape here and cut again."
- q: Can I split an image for a seamless carousel instead?
  a: "Yes. Use 1 row and 2 to 5 columns. Upload the tiles in order from left to right in one post, and the picture runs across the slides as people swipe."
- q: Will splitting make the photo blurry?
  a: "No. Each tile is cut from the full-size image with no resizing, so a tile is only as sharp as that part of the original. Start with a large photo, especially for a 3 × 3 grid."
---

<div class="tool" id="grd">
<label>Choose a photo<input id="file" type="file" accept="image/*"></label>
<p class="info" id="info" aria-live="polite">Showing a sample image. Nothing is uploaded.</p>
<canvas id="view" width="900" height="900" role="img" aria-label="Preview of the image with grid lines and tile numbers" style="width:100%;max-width:520px;height:auto;display:block;margin:12px auto;background:#eee"></canvas>
<div class="row"><label>Columns<select id="cols"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></label><label>Rows<select id="rows"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option></select></label><label>Tile shape<select id="ratio"><option value="free">Keep the photo's shape</option><option value="1">Square 1:1</option><option value="0.8">Portrait 4:5</option><option value="0.75">Portrait 3:4</option></select></label></div>
<div class="row"><label>Format<select id="fmt"><option value="jpg">JPG</option><option value="png">PNG</option></select></label><label>Number tiles in<select id="ord"><option value="ig">Posting order (last tile first)</option><option value="read">Reading order (left to right)</option></select></label></div>
<p><button type="button" class="btn" id="all">Download all tiles</button></p>
<div id="tiles" style="display:grid;gap:6px;margin-top:10px"></div>
</div>
<script>
// crop and tile rectangles for a w x h image split into rows x cols; ratio = tile width / height, or 0 to keep the photo's shape
function gridPlan(w,h,rows,cols,ratio){var cw=w,ch=h;if(ratio>0){var want=ratio*cols/rows;if(w/h>want){cw=Math.round(h*want)}else{ch=Math.round(w/want)}}
var tw=Math.floor(cw/cols),th=Math.floor(ch/rows);cw=tw*cols;ch=th*rows;var x0=Math.floor((w-cw)/2),y0=Math.floor((h-ch)/2),t=[];
for(var r=0;r<rows;r++)for(var c=0;c<cols;c++)t.push({row:r+1,col:c+1,x:x0+c*tw,y:y0+r*th,w:tw,h:th,read:r*cols+c+1,post:rows*cols-(r*cols+c)});return{x:x0,y:y0,w:cw,h:ch,tw:tw,th:th,tiles:t}}
(function(){var $=function(i){return document.getElementById(i)},v=$("view"),img=null,W=0,H=0,name="photo";
function plan(){return gridPlan(W,H,+$("rows").value,+$("cols").value,$("ratio").value==="free"?0:+$("ratio").value)}
function label(t){return $("ord").value==="ig"?t.post:t.read}
function draw(){if(!img)return;var p=plan(),k=Math.min(900/W,900/H);v.width=Math.round(W*k);v.height=Math.round(H*k);var x=v.getContext("2d");x.drawImage(img,0,0,v.width,v.height);
x.fillStyle="rgba(0,0,0,.55)";x.fillRect(0,0,v.width,p.y*k);x.fillRect(0,(p.y+p.h)*k,v.width,v.height);x.fillRect(0,p.y*k,p.x*k,p.h*k);x.fillRect((p.x+p.w)*k,p.y*k,v.width,p.h*k);
x.strokeStyle="#fff";x.lineWidth=2;x.font="bold "+Math.max(14,Math.round(p.th*k/6))+"px sans-serif";x.textAlign="center";x.textBaseline="middle";
p.tiles.forEach(function(t){x.strokeRect(t.x*k,t.y*k,t.w*k,t.h*k);x.fillStyle="rgba(0,0,0,.5)";x.beginPath();x.arc((t.x+t.w/2)*k,(t.y+t.h/2)*k,Math.max(14,p.th*k/7),0,7);x.fill();x.fillStyle="#fff";x.fillText(label(t),(t.x+t.w/2)*k,(t.y+t.h/2)*k)});
$("note").textContent="Each tile: "+p.tw+" × "+p.th+" px · "+p.tiles.length+" tiles"+(p.w<W||p.h<H?" · the darker area is cut off to fit the tile shape":"");thumbs(p)}
function cut(t,cb){var c=document.createElement("canvas"),j=$("fmt").value==="jpg";c.width=t.w;c.height=t.h;var x=c.getContext("2d");if(j){x.fillStyle="#fff";x.fillRect(0,0,t.w,t.h)}x.drawImage(img,t.x,t.y,t.w,t.h,0,0,t.w,t.h);c.toBlob(cb,j?"image/jpeg":"image/png",0.92)}
function fname(t){return name+"-"+($("ord").value==="ig"?"post-"+String(t.post).padStart(2,"0"):"tile-"+String(t.read).padStart(2,"0"))+"-r"+t.row+"c"+t.col+($("fmt").value==="jpg"?".jpg":".png")}
function save(t){cut(t,function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=fname(t);document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)})}
function thumbs(p){var box=$("tiles");box.innerHTML="";box.style.gridTemplateColumns="repeat("+$("cols").value+",1fr)";p.tiles.forEach(function(t){var b=document.createElement("button");b.type="button";b.title="Download tile "+label(t);b.style.cssText="padding:0;border:1px solid #ccc;background:#fff;cursor:pointer;font-size:12px";var c=document.createElement("canvas"),k=Math.min(1,160/t.w);c.width=Math.max(1,Math.round(t.w*k));c.height=Math.max(1,Math.round(t.h*k));c.style.cssText="width:100%;height:auto;display:block";c.getContext("2d").drawImage(img,t.x,t.y,t.w,t.h,0,0,c.width,c.height);b.appendChild(c);b.appendChild(document.createTextNode("Tile "+label(t)));b.addEventListener("click",function(){save(t)});box.appendChild(b)})}
function load(s,w,h){img=s;W=w;H=h;draw()}
var nt=document.createElement("p");nt.className="info";nt.id="note";$("all").parentNode.before(nt);
["rows","cols","ratio","fmt","ord"].forEach(function(i){$(i).addEventListener("input",draw)});
$("all").addEventListener("click",function(){var t=plan().tiles.slice().sort(function(a,b){return label(a)-label(b)}),i=0;(function next(){if(i<t.length){save(t[i++]);setTimeout(next,450)}})()});
$("file").addEventListener("change",function(){var f=this.files[0];if(!f)return;var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){name=f.name.replace(/\.[^.]+$/,"");$("info").textContent=f.name+" · "+im.naturalWidth+" × "+im.naturalHeight+" px";load(im,im.naturalWidth,im.naturalHeight);URL.revokeObjectURL(u)};im.onerror=function(){URL.revokeObjectURL(u);$("info").textContent="This browser cannot open that file. Try a JPG, PNG or WebP."};im.src=u});
var s=document.createElement("canvas");s.width=1800;s.height=1200;var c=s.getContext("2d"),g=c.createLinearGradient(0,0,0,1200);g.addColorStop(0,"#f6bd60");g.addColorStop(0.55,"#f28482");g.addColorStop(1,"#84a59d");c.fillStyle=g;c.fillRect(0,0,1800,1200);c.fillStyle="#fff3d6";c.beginPath();c.arc(900,560,170,0,7);c.fill();c.fillStyle="#3d405b";c.beginPath();c.moveTo(0,1200);c.lineTo(0,820);c.lineTo(420,600);c.lineTo(760,860);c.lineTo(1150,560);c.lineTo(1800,900);c.lineTo(1800,1200);c.fill();load(s,1800,1200)})();
</script>

## How to split a picture into a grid

1. Click **Choose a photo** and open a JPG, PNG or WebP.
2. Pick the number of **columns** and **rows**. The preview draws the grid and numbers each tile.
3. Choose a **tile shape**. Anything outside the grid is darkened in the preview and left out.
4. Click any tile to save it, or press **Download all tiles**. Your browser may ask once to allow several downloads.

## Common grid sizes

| Grid | Tiles | Good for |
| --- | --- | --- |
| 3 columns × 1 row | 3 | One row across a profile grid |
| 3 × 2 | 6 | A wide banner over two rows |
| 3 × 3 | 9 | A large picture that fills a whole profile screen |
| 2 to 5 columns × 1 row | 2 to 5 | A seamless panorama carousel |
| 2 × 2 or 4 × 4 | 4 or 16 | Printing a poster in pieces on A4 or Letter paper |

## How to post a grid on Instagram so it lines up

1. **Post in reverse.** The profile shows the newest post top left, so post the bottom-right tile first. With **Posting order** selected, tile 1 is the one to post first and the file names start with `post-01`.
2. **Post every tile in one go**, with nothing else in between, so no other post shifts the rows.
3. **Keep to rows of three.** Profile grids are three posts wide, so a grid with 3 columns stays aligned. Any other width breaks up across rows.
4. **Match the thumbnail shape.** The app decides how profile thumbnails are cropped, and this can change. Look at your own profile first, and if the thumbnails are taller than square, choose a portrait tile shape here that matches before you cut.

Remember that each tile is also a post on its own in people's feeds, so a piece with only sky or a corner of a face can look odd there.

## How to make a seamless carousel

Choose **1 row** and **2 to 5 columns**, set the order to **Reading order**, and upload all tiles in one carousel post from left to right. As people swipe, the picture continues from one slide to the next. A wide landscape or a group photo works best.

## How sharp will each tile be?

The tool cuts tiles straight from the original pixels with no scaling. The note under the preview shows each tile's size. A 3 × 3 grid from a 3,000 px wide photo gives tiles about 1,000 px wide, which is plenty for social media. From a 1,200 px photo you get 400 px tiles, which can look soft when someone taps a tile to view it full size.

Need to prepare the photo first? Fix the frame with [crop image](/crop-image/), fit it to a post size with the [Instagram photo resizer](/instagram-photo-resizer/), or combine several pictures into one with the [collage maker](/collage-maker/).

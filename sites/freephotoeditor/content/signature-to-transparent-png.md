---
title: 'Signature to Transparent PNG: Remove the Paper Background'
listTitle: Signature to PNG
description: "Turn a photo of your signature into a clean transparent PNG. Removes paper and shadows, trims the edges and can recolor the ink. Free, nothing is uploaded."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 25
answer: "To make a transparent signature, sign in dark ink on plain white paper, take a photo and open it in the tool above. It removes the paper, even with a soft shadow across it, trims the empty space and gives you a PNG to place on a document. You can also draw the signature on screen. Nothing leaves your device."
date: 2026-12-17
faq:
- q: How do I make the background of my signature transparent?
  a: "Open the photo here and the paper is removed straight away. If grey patches stay, move Paper removal to the right. If thin strokes vanish, move it to the left. Then download the PNG."
- q: Why does my signature still have a white box around it?
  a: "The file was probably saved as a JPG, which cannot store transparency, or pasted through an app that flattened it. Use the PNG from this page and insert it as a picture file."
- q: Can I add this PNG to a PDF or Word file?
  a: "Yes. Insert it as an image, then resize it and place it on the signature line. Adobe Acrobat Sign also lets you import a signature file in .bmp, .png, .gif or .jpg format."
- q: Is a signature image legally valid?
  a: "That depends on the country, the document and what the other side accepts. For contracts and official forms, ask which type of signature they need before you send it."
sources:
- title: 'Adobe Acrobat Sign: Create and edit your signature (updated Aug 2026)'
  url: https://helpx.adobe.com/sign/using/user-profile/my-signature.html
---

<div class="tool" id="sig">
<div class="row"><label>Photo or scan of your signature<input id="file" type="file" accept="image/*"></label><label>Or<button type="button" id="drawBtn" style="display:block;width:100%;margin-top:0">Draw it on screen</button></label></div>
<div id="pad" hidden><p class="info">Sign in the box with a finger, pen or mouse.</p><canvas id="padc" width="1200" height="420" aria-label="Signature drawing area" style="width:100%;height:auto;display:block;background:#fff;border:1px solid var(--line);touch-action:none;cursor:crosshair"></canvas><p style="margin:10px 0"><button type="button" id="clr">Clear</button></p></div>
<div class="row"><label>Paper removal<input id="t" type="range" min="5" max="70" value="25"></label><label>Ink color<select id="ink"><option value="own">Keep the original</option><option value="#000000">Black</option><option value="#1a3a8f">Blue</option><option value="pick">Choose a color</option></select></label><label id="lk" style="display:none">Custom color<input id="col" type="color" style="height:44px;padding:4px" value="#0b6e4f"></label></div>
<div class="row"><label>Remove dust and specks<select id="sp"><option value="0">Off</option><option value="1" selected>Small</option><option value="4">Strong</option></select></label><label>Preview on<select id="bg"><option value="c">Checkerboard</option><option value="w">White page</option><option value="y">Colored page</option></select></label></div>
<p class="info" id="info" aria-live="polite">Showing a sample. Nothing is uploaded.</p>
<canvas id="view" role="img" aria-label="Signature preview with the background removed" style="max-width:100%;max-height:340px;height:auto;display:block;margin:12px 0;border:1px solid var(--line)"></canvas>
<a class="btn" id="dl" href="#">Download PNG</a>
</div>
<script>
// paper brightness per block, taken from the bright end of each block, then smoothed
function paperMap(d,w,h,n){var bw=Math.ceil(w/n),bh=Math.ceil(h/n),m=new Float32Array(bw*bh*3),i,j,c;
for(j=0;j<bh;j++)for(i=0;i<bw;i++){var H=[new Uint32Array(256),new Uint32Array(256),new Uint32Array(256)],k=0;for(var y=j*n;y<Math.min(h,j*n+n);y+=2)for(var x=i*n;x<Math.min(w,i*n+n);x+=2){var p=(y*w+x)*4;H[0][d[p]]++;H[1][d[p+1]]++;H[2][d[p+2]]++;k++}
for(c=0;c<3;c++){var left=k*0.2,v=255;while(v>0&&(left-=H[c][v])>0)v--;m[(j*bw+i)*3+c]=v}}
function pass(fn){var o=new Float32Array(m.length);for(var j=0;j<bh;j++)for(var i=0;i<bw;i++)for(var c=0;c<3;c++){var a=[];for(var y=Math.max(0,j-1);y<=Math.min(bh-1,j+1);y++)for(var x=Math.max(0,i-1);x<=Math.min(bw-1,i+1);x++)a.push(m[(y*bw+x)*3+c]);o[(j*bw+i)*3+c]=fn(a)}m=o}
pass(function(a){return Math.max.apply(null,a)});pass(function(a){return a.reduce(function(s,v){return s+v},0)/a.length});
return function(x,y,c){var fx=Math.min(bw-1,Math.max(0,x/n-0.5)),fy=Math.min(bh-1,Math.max(0,y/n-0.5)),x0=fx|0,y0=fy|0,x1=Math.min(bw-1,x0+1),y1=Math.min(bh-1,y0+1),u=fx-x0,v=fy-y0;return(m[(y0*bw+x0)*3+c]*(1-u)+m[(y0*bw+x1)*3+c]*u)*(1-v)+(m[(y1*bw+x0)*3+c]*(1-u)+m[(y1*bw+x1)*3+c]*u)*v}}
// how much darker than the paper each pixel is, 0 to 1, using the strongest color channel
function inkMap(d,w,h){var P=paperMap(d,w,h,Math.max(16,Math.round(Math.max(w,h)/24))),o=new Float32Array(w*h);for(var y=0,q=0;y<h;y++)for(var x=0;x<w;x++,q++){var r=1;for(var c=0;c<3;c++)r=Math.min(r,d[q*4+c]/Math.max(1,P(x,y,c)));o[q]=1-r}return o}
// opacity from ink strength: below t is paper, well above t is solid ink
function inkAlpha(m,t){var a=new Uint8ClampedArray(m.length),hi=Math.min(1,t+0.22);for(var i=0;i<m.length;i++)a[i]=Math.round(255*Math.min(1,Math.max(0,(m[i]-t)/(hi-t))));return a}
// clear connected marks smaller than min pixels
function dropSpecks(a,w,h,min){if(!min)return a;var seen=new Uint8Array(a.length),st=[];for(var i=0;i<a.length;i++){if(!a[i]||seen[i])continue;st.length=0;st.push(i);seen[i]=1;for(var k=0;k<st.length;k++){var p=st[k],x=p%w,y=(p-x)/w;for(var dy=-1;dy<=1;dy++)for(var dx=-1;dx<=1;dx++){var X=x+dx,Y=y+dy,q=Y*w+X;if(X>=0&&Y>=0&&X<w&&Y<h&&a[q]&&!seen[q]){seen[q]=1;st.push(q)}}}if(st.length<min)for(k=0;k<st.length;k++)a[st[k]]=0}return a}
function inkBox(a,w,h){var x0=w,y0=h,x1=-1,y1=-1;for(var y=0,i=0;y<h;y++)for(var x=0;x<w;x++,i++)if(a[i]>24){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}return x1<0?null:[x0,y0,x1-x0+1,y1-y0+1]}
(function(){var $=function(i){return document.getElementById(i)},D=null,W=0,H=0,M=null,name="signature",out=null,label="Showing a sample. Nothing is uploaded.";
function load(src,w,h){var k=Math.min(1,2000/Math.max(w,h)),c=document.createElement("canvas");W=c.width=Math.max(1,Math.round(w*k));H=c.height=Math.max(1,Math.round(h*k));var x=c.getContext("2d",{willReadFrequently:true});x.fillStyle="#fff";x.fillRect(0,0,W,H);x.drawImage(src,0,0,W,H);D=x.getImageData(0,0,W,H).data;M=inkMap(D,W,H);draw()}
function draw(){if(!M)return;var a=dropSpecks(inkAlpha(M,$("t").value/100),W,H,Math.round(+$("sp").value*W*H/25000)),b=inkBox(a,W,H),v=$("view"),x=v.getContext("2d"),col=$("ink").value;$("lk").style.display=col==="pick"?"":"none";
if(!b){v.width=600;v.height=160;out=null;$("info").textContent="No ink found. Move Paper removal to the left, or try a darker pen.";return}
var rgb;if(col==="own"){var s=[0,0,0],n=0;for(var i=0;i<a.length;i++)if(a[i]>250){s[0]+=D[i*4];s[1]+=D[i*4+1];s[2]+=D[i*4+2];n++}rgb=n?s.map(function(q){return Math.round(q/n)}):[0,0,0]}else{var hx=col==="pick"?$("col").value:col;rgb=[1,3,5].map(function(i){return parseInt(hx.substr(i,2),16)})}
var pad=Math.round(Math.max(b[2],b[3])*0.03)+2,w=b[2]+pad*2,h=b[3]+pad*2,im=new ImageData(w,h);for(var y=0;y<b[3];y++)for(var X=0;X<b[2];X++){var p=((y+pad)*w+X+pad)*4;im.data[p]=rgb[0];im.data[p+1]=rgb[1];im.data[p+2]=rgb[2];im.data[p+3]=a[(y+b[1])*W+X+b[0]]}
out=document.createElement("canvas");out.width=w;out.height=h;out.getContext("2d").putImageData(im,0,0);v.width=w;v.height=h;x.clearRect(0,0,w,h);x.drawImage(out,0,0);var g=$("bg").value;v.style.background=g==="w"?"#fff":g==="y"?"#f6e7b4":"repeating-conic-gradient(#ddd 0 25%,#fff 0 50%) 0 0/16px 16px";
$("info").textContent=label+" Result: "+w+" × "+h+" px."}
$("file").addEventListener("change",function(){var f=this.files[0];if(!f)return;var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){name=f.name.replace(/\.[^.]+$/,"");label="Your photo, processed on this device.";$("pad").hidden=true;load(im,im.naturalWidth,im.naturalHeight);URL.revokeObjectURL(u)};im.onerror=function(){URL.revokeObjectURL(u);$("info").textContent="This browser cannot open that file. Try a JPG or PNG."};im.src=u});
var pc=$("padc"),px=pc.getContext("2d"),last=null;function wipe(){px.fillStyle="#fff";px.fillRect(0,0,1200,420)}
function at(e){var r=pc.getBoundingClientRect();return[(e.clientX-r.left)/r.width*1200,(e.clientY-r.top)/r.height*420]}
function line(p){px.strokeStyle="#111";px.lineWidth=7;px.lineCap=px.lineJoin="round";px.beginPath();px.moveTo(last[0],last[1]);px.lineTo(p[0]+0.01,p[1]);px.stroke();last=p}
pc.addEventListener("pointerdown",function(e){e.preventDefault();try{pc.setPointerCapture(e.pointerId)}catch(z){}last=at(e);line(last)});pc.addEventListener("pointermove",function(e){if(last)line(at(e))});
function up(){if(last){last=null;name="signature";label="Your drawing.";load(pc,1200,420)}}pc.addEventListener("pointerup",up);pc.addEventListener("pointercancel",up);
$("drawBtn").addEventListener("click",function(){$("pad").hidden=false;wipe()});$("clr").addEventListener("click",wipe);
$("dl").addEventListener("click",function(e){e.preventDefault();if(!out)return;out.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-transparent.png";document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},"image/png")});
["t","ink","col","sp","bg"].forEach(function(i){$(i).addEventListener("input",draw)});
var s=document.createElement("canvas");s.width=1100;s.height=500;var c=s.getContext("2d"),gr=c.createLinearGradient(0,0,1100,500);gr.addColorStop(0,"#f4f1ea");gr.addColorStop(1,"#a9a59c");c.fillStyle=gr;c.fillRect(0,0,1100,500);c.strokeStyle="#20306e";c.lineWidth=8;c.lineCap=c.lineJoin="round";c.beginPath();c.moveTo(180,330);c.bezierCurveTo(260,60,360,80,300,300);c.bezierCurveTo(280,390,220,340,330,270);c.bezierCurveTo(400,220,420,260,400,300);c.bezierCurveTo(420,240,480,230,470,300);c.bezierCurveTo(500,230,560,230,550,300);c.bezierCurveTo(640,330,620,120,680,130);c.bezierCurveTo(730,150,640,290,690,300);c.bezierCurveTo(760,300,800,220,900,250);c.stroke();c.lineWidth=5;c.beginPath();c.moveTo(240,390);c.quadraticCurveTo(560,340,920,370);c.stroke();load(s,1100,500)})();
</script>

## How to make a transparent signature

1. **Sign on plain white paper** with a black or blue pen. A gel pen or felt tip gives stronger lines than a pencil.
2. **Photograph it from straight above** in daylight, close enough that the signature fills most of the frame.
3. Open the photo above. The paper disappears and the empty edges are trimmed.
4. Adjust **Paper removal** until the lines look solid and the checkerboard shows through everywhere else.
5. Press **Download PNG**.

No pen nearby? Press **Draw it on screen** and sign with a finger or stylus.

## Which settings fix which problem?

| What you see | What to do |
| --- | --- |
| Grey haze or paper texture | Move Paper removal to the right |
| Thin or broken strokes | Move Paper removal to the left |
| Dots around the signature | Set dust removal to Strong |
| A dot over an i disappeared | Set dust removal to Off |
| Lines from ruled paper | Sign again on blank paper |
| Ink looks faded | Choose Black or Blue as the ink color |

## Why shadows do not spoil the result

A simple background remover deletes everything lighter than one fixed shade. With a shadow across the page, that either leaves a grey patch or eats part of the ink. This tool measures the paper brightness in small blocks across the photo and compares each pixel with the paper next to it, so a gentle shadow is treated as paper. A hard shadow edge, such as your phone's outline, can still show, so keep it off the signature.

## How to put the signature on a document

- **Word or Google Docs:** insert it as a picture, then set the text wrapping so it can sit over the line.
- **PDF:** use the add image or sign option in your PDF app.
- **Image of a form:** open the form in a layout app and place the PNG on top.

Keep the PNG format. If a site accepts only JPG, the background will turn solid, so convert it with [PNG to JPG](/png-to-jpg/) and choose white.

## Keep your signature file safe

Anyone with a clean copy of your signature can paste it into a document. Store it in a private folder, avoid sending the PNG by itself, and flatten or lock the finished document where your app allows it. This page does the work inside your browser, so there is no copy on a server.

Need a smaller file for an upload form? Use [resize image](/resize-image/). To straighten a tilted photo first, use [rotate image](/rotate-flip-image/).

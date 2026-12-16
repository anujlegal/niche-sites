---
title: 'Change Image DPI to 300 Online: Free, No Quality Loss'
listTitle: Change image DPI
description: "Set a JPG or PNG to 300 DPI, 72 DPI or any value without changing a single pixel. Check the current DPI and the print size in inches and cm. No upload."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 23
answer: "To change an image to 300 DPI, choose your JPG or PNG above, keep 300 in the box and download. Only the DPI label inside the file changes, so the pixels and quality stay the same. Print size is pixels divided by DPI: a 3000 × 2400 px photo prints at 10 × 8 inches at 300 DPI."
date: 2026-12-16
faq:
- q: Does changing the DPI improve image quality?
  a: "No. It changes the suggested print size, not the detail. A 600 × 400 px picture is still 600 × 400 px at 300 DPI, and it would print at only 2 × 1.33 inches."
- q: How do I check the DPI of an image?
  a: "Open it in the tool above. The current value is shown straight away. If the file has no DPI saved, the tool says so, and programs then use their own default."
- q: Are DPI and PPI the same thing?
  a: "Strictly, PPI counts pixels per inch in an image and DPI counts ink dots from a printer. Most apps, forms and print shops say DPI for both."
- q: Why does a website say my photo must be 300 DPI?
  a: "Usually it means the photo needs enough pixels for the print size. If the form checks the label too, setting it to 300 here will pass that check, but also make sure the pixel size is large enough."
---

<div class="tool" id="dpi">
<label>Choose a JPG or PNG<input id="file" type="file" accept="image/jpeg,image/png,.jpg,.jpeg,.png"></label>
<p class="info" id="info">Your image stays on your device. Nothing is uploaded.</p>
<div class="row"><label>New DPI<input id="val" type="number" value="300" min="1" max="9600" step="1"></label><label>Common values<select id="pre"><option value="300">300 (print)</option><option value="72">72 (older screen default)</option><option value="96">96 (Windows default)</option><option value="150">150 (posters)</option><option value="600">600 (line art)</option><option value="">Custom</option></select></label></div>
<div class="row"><label>Width (px)<input id="w" type="number" value="3000" min="1" step="1"></label><label>Height (px)<input id="h" type="number" value="2400" min="1" step="1"></label></div>
<div class="result" id="out" aria-live="polite"></div>
<p style="margin-top:16px"><button type="button" id="save" disabled>Download with new DPI</button></p>
</div>
<script>
var DPI=(function(){
function u16(b,o,le){return le?b[o]|b[o+1]<<8:b[o]<<8|b[o+1]}
function u32(b,o,le){return(le?b[o]|b[o+1]<<8|b[o+2]<<16|b[o+3]<<24:b[o]<<24|b[o+1]<<16|b[o+2]<<8|b[o+3])>>>0}
function p16(b,o,v,le){b[o+(le?0:1)]=v&255;b[o+(le?1:0)]=v>>8&255}
function p32(b,o,v,le){for(var i=0;i<4;i++)b[o+(le?i:3-i)]=v>>>8*i&255}
function str(b,o,s){for(var i=0;i<s.length;i++)if(b[o+i]!==s.charCodeAt(i))return false;return true}
var T=null;function crc(b,s,e){if(!T){T=[];for(var n=0;n<256;n++){var c=n;for(var k=0;k<8;k++)c=c&1?0xEDB88320^c>>>1:c>>>1;T[n]=c>>>0}}var r=0xFFFFFFFF;for(;s<e;s++)r=T[(r^b[s])&255]^r>>>8;return(r^0xFFFFFFFF)>>>0}
function kind(b){return b[0]===0xFF&&b[1]===0xD8?"jpg":b[0]===0x89&&str(b,1,"PNG")?"png":null}
function segs(b){var o=2,L=[];while(o+4<=b.length&&b[o]===0xFF){var m=b[o+1];if(m===0xFF){o++;continue}if(m===0xDA||m===0xD9)break;var n=u16(b,o+2);L.push({m:m,o:o,d:o+4,e:o+2+n});o+=2+n}return L}
// finds resolution tags in the main EXIF directory
function exif(b,s){var t=s.d+6,le=b[t]===0x49;if(u16(b,t+2,le)!==42)return null;var i=t+u32(b,t+4,le);if(i+2>s.e)return null;var n=u16(b,i,le),r={le:le};for(var k=0;k<n;k++){var q=i+2+k*12;if(q+12>s.e)break;var g=u16(b,q,le);if(g===0x11A||g===0x11B){var v=t+u32(b,q+8,le);if(v+8<=s.e)r[g===0x11A?"x":"y"]=v}if(g===0x128)r.u=q+8}return r.x&&r.y?r:null}
function info(b){var L=segs(b),r={};L.forEach(function(s){if(s.m===0xE0&&str(b,s.d,"JFIF\0"))r.jfif=s;if(s.m===0xE1&&str(b,s.d,"Exif\0\0")&&!r.exif)r.exif=exif(b,s);if(s.m===0xEE&&str(b,s.d,"Adobe"))r.adobe=b[s.d+11];
if(s.m===0xED&&str(b,s.d,"Photoshop 3.0\0")){var o=s.d+14;while(o+12<=s.e&&str(b,o,"8BIM")){var id=u16(b,o+4),nl=b[o+6]+1;nl+=nl&1;var z=u32(b,o+6+nl),D=o+10+nl;if(id===0x3ED&&D+16<=s.e)r.ps=D;o=D+z+(z&1)}}
if(s.m>=0xC0&&s.m<=0xCF&&s.m!==0xC4&&s.m!==0xC8&&s.m!==0xCC){r.h=u16(b,s.d+1);r.w=u16(b,s.d+3);r.n=b[s.d+5]}});return r}
function read(b){var k=kind(b),r,v;if(k==="jpg"){r=info(b);v=null;if(r.exif){var e=r.exif,d=u32(b,e.x+4,e.le),un=e.u?u16(b,e.u,e.le):2;if(d&&un!==1)v=u32(b,e.x,e.le)/d*(un===3?2.54:1)}
if(!v&&r.jfif){var q=b[r.jfif.d+7],x=u16(b,r.jfif.d+8);if(q&&x)v=x*(q===2?2.54:1)}return{kind:k,w:r.w,h:r.h,dpi:v||null}}
if(k==="png"){v=null;for(var o=8;o+12<=b.length;){var n=u32(b,o);if(str(b,o+4,"pHYs")&&b[o+16]===1)v=u32(b,o+8)*0.0254;if(str(b,o+4,"IDAT"))break;o+=12+n}return{kind:k,w:u32(b,16),h:u32(b,20),dpi:v}}return null}
function join(a){var n=a.reduce(function(s,x){return s+x.length},0),r=new Uint8Array(n),o=0;a.forEach(function(x){r.set(x,o);o+=x.length});return r}
function set(src,dpi){var k=kind(src),b;dpi=Math.max(1,Math.min(65535,Math.round(dpi)));
if(k==="jpg"){b=new Uint8Array(src);var r=info(b),ok=false;if(r.jfif){b[r.jfif.d+7]=1;p16(b,r.jfif.d+8,dpi);p16(b,r.jfif.d+10,dpi);ok=true}
if(r.exif){var e=r.exif;[e.x,e.y].forEach(function(o){p32(b,o,dpi,e.le);p32(b,o+4,1,e.le)});if(e.u)p16(b,e.u,2,e.le);ok=true}
if(r.ps){[0,8].forEach(function(o){p16(b,r.ps+o,dpi);p16(b,r.ps+o+2,0);p16(b,r.ps+o+4,1)})}
if(!ok){if(r.adobe===0&&r.n===3)return null;b=join([b.subarray(0,2),new Uint8Array([255,0xE0,0,16,74,70,73,70,0,1,1,1,dpi>>8,dpi&255,dpi>>8,dpi&255,0,0]),b.subarray(2)])}return b}
if(k==="png"){var parts=[src.subarray(0,33)],c=new Uint8Array(21),m=Math.round(dpi/0.0254);p32(c,0,9);[112,72,89,115].forEach(function(v,i){c[4+i]=v});p32(c,8,m);p32(c,12,m);c[16]=1;p32(c,17,crc(c,4,17));parts.push(c);for(var o=33;o+12<=src.length;){var n=u32(src,o);if(!str(src,o+4,"pHYs"))parts.push(src.subarray(o,o+12+n));o+=12+n}return join(parts)}return null}
return{read:read,set:set}})();
(function(){var $=function(i){return document.getElementById(i)},buf=null,meta=null,name="image";
function f(x){return(Math.round(x*100)/100).toLocaleString("en-US")}
function show(){var d=parseFloat($("val").value),w=parseFloat($("w").value),h=parseFloat($("h").value),o=$("out"),ok=d>=1&&d<=9600;$("save").disabled=!(buf&&ok);
if(!(ok&&w>0&&h>0)){o.textContent="Enter a DPI from 1 to 9600 and the pixel size.";return}
d=Math.round(d);o.innerHTML="Print size at "+d+" DPI<span class=big>"+f(w/d)+" × "+f(h/d)+" in</span>"+f(w/d*2.54)+" × "+f(h/d*2.54)+" cm · "+w+" × "+h+" px"+(meta?"<br>DPI saved in your file now: "+(meta.dpi?f(Math.abs(meta.dpi-Math.round(meta.dpi))<0.05?Math.round(meta.dpi):meta.dpi):"none"):"")}
$("val").addEventListener("input",function(){var v=$("val").value,p=$("pre");p.value=[].some.call(p.options,function(o){return o.value===v})?v:"";show()});
$("pre").addEventListener("input",function(){if(this.value){$("val").value=this.value;show()}});["w","h"].forEach(function(i){$(i).addEventListener("input",show)});
$("file").addEventListener("change",function(){var fl=this.files[0];if(!fl)return;var rd=new FileReader();rd.onload=function(){var b=new Uint8Array(rd.result),r=DPI.read(b);if(!r||!r.w){buf=meta=null;$("w").readOnly=$("h").readOnly=false;$("info").textContent="This is not a JPG or PNG file. Convert it first, then try again.";show();return}
buf=b;meta=r;name=fl.name.replace(/\.[^.]+$/,"");$("w").value=r.w;$("h").value=r.h;$("w").readOnly=$("h").readOnly=true;$("info").textContent=fl.name+" loaded on your device. Nothing is uploaded.";show()};rd.onerror=function(){$("info").textContent="The file could not be read."};rd.readAsArrayBuffer(fl)});
$("save").addEventListener("click",function(){var d=Math.round(parseFloat($("val").value)),b=DPI.set(buf,d);if(!b){$("info").textContent="This JPG uses an unusual color layout, so the DPI cannot be changed safely. Save it again as a normal JPG first.";return}
var a=document.createElement("a"),u=URL.createObjectURL(new Blob([b],{type:meta.kind==="jpg"?"image/jpeg":"image/png"}));a.href=u;a.download=name+"-"+d+"dpi."+(meta.kind==="jpg"?"jpg":"png");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},5000);$("info").textContent="Saved at "+d+" DPI. Same "+meta.w+" × "+meta.h+" pixels."});show()})();
</script>

No image to hand? Type a width and height in pixels to see the print size.

## How to change image DPI

1. Click **Choose a JPG or PNG**. The current DPI and size appear.
2. Type the new value, or pick **300 (print)**.
3. Click **Download with new DPI**.

The tool edits only the small resolution note in the file. It does not save the picture again, so a JPG loses no quality.

## What does DPI do to a picture?

DPI tells a printer or layout app how tightly to pack the pixels on paper. The same file gets smaller on paper as the DPI goes up. On a phone or website, the DPI label normally makes no difference, because the page uses the pixel size.

**Print size in inches = pixels ÷ DPI**

| 3000 × 2400 px photo | Print size |
| --- | --- |
| 72 DPI | 41.67 × 33.33 in |
| 150 DPI | 20 × 16 in |
| 300 DPI | 10 × 8 in |
| 600 DPI | 5 × 4 in |

## How many pixels do you need for 300 DPI?

| Print size | Pixels at 300 DPI | Pixels at 150 DPI |
| --- | --- | --- |
| 4 × 6 in | 1200 × 1800 | 600 × 900 |
| 5 × 7 in | 1500 × 2100 | 750 × 1050 |
| 8 × 10 in | 2400 × 3000 | 1200 × 1500 |
| A4 (210 × 297 mm) | 2480 × 3508 | 1240 × 1754 |
| Letter (8.5 × 11 in) | 2550 × 3300 | 1275 × 1650 |
| 16 × 20 in | 4800 × 6000 | 2400 × 3000 |

300 DPI is the usual target for photos held in the hand. Posters seen from further away can use 150 DPI or less.

## My photo is too small for 300 DPI. What now?

- **Print it smaller.** Divide the pixels by 300 to find the largest sharp size.
- **Accept a lower DPI.** At 200 DPI, many photos still look good at arm's length.
- **Find the original.** Pictures sent through chat apps are often shrunk. Ask for the full-size file.
- **Do not expect upscaling to fix it.** Adding pixels with the [image resizer](/resize-image/) makes the file larger, but it cannot bring back detail that was never there.

## Does this work with WebP or HEIC?

No, this tool changes JPG and PNG only. Use [WebP to JPG](/webp-to-jpg/) or read [how to turn HEIC into JPG](/heic-to-jpg/) first. Making a print for an ID application? The [passport photo maker](/passport-photo-maker/) sets the right size for you, and the [crop tool](/crop-image/) can match your photo to a frame shape.

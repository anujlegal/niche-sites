---
title: 'Remove EXIF Data and Location From Photos, Free'
listTitle: Remove EXIF and location
description: "See the GPS location, camera and date hidden in a photo, then remove all EXIF metadata in your browser. JPGs keep full quality. Nothing is uploaded."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 32
answer: "To remove location and other EXIF data from a photo, open it above. The tool shows what the file contains, such as GPS coordinates, camera model and the time it was taken, then saves a clean copy. JPGs and PNGs are cleaned without re-compressing, so quality stays the same. Everything runs on your device."
date: 2026-12-19
faq:
- q: What is EXIF data?
  a: "EXIF is information a camera or phone stores inside a photo file, such as the date and time, camera and lens, exposure settings and, if location was on, the GPS coordinates where it was taken. You do not see it in the picture itself."
- q: Does removing EXIF data reduce photo quality?
  a: "Not here for JPG and PNG files. The tool cuts out the metadata blocks and leaves the image data untouched. Other formats, such as WebP, are redrawn and saved as JPG or PNG, which re-compresses them."
- q: Will my photo turn sideways after removing EXIF?
  a: "No. Phones often store a rotation flag in EXIF instead of turning the pixels. The tool keeps only that one flag in a clean JPG, so the photo still shows the right way up, with no location or camera details."
- q: Do social media sites remove location from photos?
  a: "Many large platforms say they strip some metadata, but policies differ and change, and email, messaging apps and file-sharing links often send the original file. Cleaning the photo yourself first is the safe option."
sources:
- title: 'Apple Support: Manage location metadata in Photos, Personal Safety User Guide (Sep 2026)'
  url: https://support.apple.com/guide/personal-safety/manage-location-metadata-in-photos-ips0d7a5df82/web
---

<div class="tool" id="ex">
<label>Choose a photo<input id="file" type="file" accept="image/*"></label>
<p class="info" id="info" aria-live="polite">Choose a JPG, PNG or WebP. Nothing is uploaded: the file is read and cleaned on your device.</p>
<div id="found"></div>
<a class="btn" id="dl" href="#" style="display:none">Download clean photo</a>
</div>
<script>
var EX={
u16:function(b,o,le){return le?b[o]|b[o+1]<<8:b[o]<<8|b[o+1]},
u32:function(b,o,le){return le?(b[o]|b[o+1]<<8|b[o+2]<<16|b[o+3]<<24)>>>0:(b[o]<<24|b[o+1]<<16|b[o+2]<<8|b[o+3])>>>0},
kind:function(b){if(b[0]===0xFF&&b[1]===0xD8)return"jpg";if(b[0]===0x89&&b[1]===0x50&&b[2]===0x4E&&b[3]===0x47)return"png";return"other"},
// list JPEG segments up to the start of the image data
segs:function(b){var L=[],i=2;while(i+4<=b.length&&b[i]===0xFF){var m=b[i+1];if(m===0xD8||(m>=0xD0&&m<=0xD7)||m===0x01){i+=2;continue}if(m===0xFF){i++;continue}var len=EX.u16(b,i+2,false);L.push({m:m,s:i,e:i+2+len,d:i+4});if(m===0xDA)break;i+=2+len}return L},
str:function(b,o,s){for(var k=0;k<s.length;k++)if(b[o+k]!==s.charCodeAt(k))return false;return true},
// read the tags people care about from an EXIF (TIFF) block
tiff:function(b,t,end){var le=b[t]===0x49,r={};if(EX.u16(b,t+2,le)!==42)return r;
function ifd(off,cb){var i=t+off;if(off<8||i+2>end)return;var n=EX.u16(b,i,le);for(var k=0;k<n;k++){var q=i+2+k*12;if(q+12>end)return;cb(EX.u16(b,q,le),EX.u16(b,q+2,le),EX.u32(b,q+4,le),q+8)}}
function ascii(c,p){var o=c>4?t+EX.u32(b,p,le):p,s="";for(var k=0;k<c&&o+k<end&&b[o+k];k++)s+=String.fromCharCode(b[o+k]);return s.trim()}
function rat(p,k){var o=t+EX.u32(b,p,le)+k*8;if(o+8>end)return 0;var d=EX.u32(b,o+4,le);return d?EX.u32(b,o,le)/d:0}
var exifOff=0,gpsOff=0;ifd(EX.u32(b,t+4,le),function(tag,ty,c,p){if(tag===0x010F)r.make=ascii(c,p);if(tag===0x0110)r.model=ascii(c,p);if(tag===0x0112)r.orientation=EX.u16(b,p,le);if(tag===0x0132)r.date=ascii(c,p);if(tag===0x0131)r.software=ascii(c,p);if(tag===0x8769)exifOff=EX.u32(b,p,le);if(tag===0x8825)gpsOff=EX.u32(b,p,le)});
if(exifOff)ifd(exifOff,function(tag,ty,c,p){if(tag===0x9003)r.date=ascii(c,p);if(tag===0xA434)r.lens=ascii(c,p)});
if(gpsOff){var g={};ifd(gpsOff,function(tag,ty,c,p){if(tag===1)g.latRef=String.fromCharCode(b[p]);if(tag===3)g.lonRef=String.fromCharCode(b[p]);if(tag===2&&c===3)g.lat=rat(p,0)+rat(p,1)/60+rat(p,2)/3600;if(tag===4&&c===3)g.lon=rat(p,0)+rat(p,1)/60+rat(p,2)/3600});r.gps=true;
if(g.lat!==undefined&&g.lon!==undefined)r.gps={lat:g.latRef==="S"?-g.lat:g.lat,lon:g.lonRef==="W"?-g.lon:g.lon}}
return r},
scan:function(b){var k=EX.kind(b),r={kind:k,blocks:[]};if(k==="jpg"){EX.segs(b).forEach(function(s){if(s.m===0xE1&&EX.str(b,s.d,"Exif\0\0")){r.blocks.push("EXIF");Object.assign(r,EX.tiff(b,s.d+6,s.e))}else if(s.m===0xE1)r.blocks.push("XMP");else if(s.m===0xED)r.blocks.push("IPTC");else if(s.m===0xFE)r.blocks.push("Comment");else if(s.m>=0xE3&&s.m<=0xEF)r.blocks.push("APP"+(s.m-0xE0))})}
else if(k==="png"){EX.chunks(b).forEach(function(c){if(EX.DROP.indexOf(c.t)>=0)r.blocks.push(c.t);if(c.t==="eXIf")Object.assign(r,EX.tiff(b,c.d,c.d+c.n))})}return r},
// a tiny EXIF block holding only the orientation flag, so the photo stays the right way up
orient:function(v){return new Uint8Array([0xFF,0xE1,0,34,0x45,0x78,0x69,0x66,0,0,0x4D,0x4D,0,42,0,0,0,8,0,1,0x01,0x12,0,3,0,0,0,1,0,v,0,0,0,0,0,0])},
// keep JFIF (APP0), the colour profile (APP2), Adobe colour flag (APP14) and all image data; drop EXIF, XMP, IPTC, comments and maker blocks
cleanJpg:function(b,o){var out=[b.subarray(0,2)],placed=!(o>1&&o<=8);EX.segs(b).forEach(function(s){if(s.m===0xDA){if(!placed){out.push(EX.orient(o));placed=true}out.push(b.subarray(s.s));return}
if(!placed&&s.m!==0xE0){out.push(EX.orient(o));placed=true}if(s.m<0xE0||s.m===0xE0||s.m===0xE2||s.m===0xEE)out.push(b.subarray(s.s,s.e))});
var n=0;out.forEach(function(p){n+=p.length});var r=new Uint8Array(n),i=0;out.forEach(function(p){r.set(p,i);i+=p.length});return r},
DROP:["eXIf","tEXt","zTXt","iTXt","tIME"],
chunks:function(b){var L=[],i=8;while(i+12<=b.length){var n=EX.u32(b,i,false),t=String.fromCharCode(b[i+4],b[i+5],b[i+6],b[i+7]);L.push({t:t,s:i,e:i+12+n,d:i+8,n:n});i+=12+n;if(t==="IEND")break}return L},
cleanPng:function(b){var parts=[b.subarray(0,8)];EX.chunks(b).forEach(function(c){if(EX.DROP.indexOf(c.t)<0)parts.push(b.subarray(c.s,c.e))});var n=0;parts.forEach(function(p){n+=p.length});var r=new Uint8Array(n),i=0;parts.forEach(function(p){r.set(p,i);i+=p.length});return r}};
(function(){var $=function(i){return document.getElementById(i)},url=null;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function kb(n){return n<1048576?(n/1024).toFixed(1)+" KB":(n/1048576).toFixed(2)+" MB"}
function ready(blob,name,note){if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(blob);var a=$("dl");a.href=url;a.download=name;a.style.display="";a.onclick=null;$("info").textContent+=" "+note}
$("file").addEventListener("change",function(){var f=this.files[0];if(!f)return;$("dl").style.display="none";var base=f.name.replace(/\.[^.]+$/,"");
f.arrayBuffer().then(function(ab){var b=new Uint8Array(ab),r=EX.scan(b),rows=[];
if(r.gps&&r.gps.lat!==undefined)rows.push(["GPS location","<strong>"+r.gps.lat.toFixed(5)+", "+r.gps.lon.toFixed(5)+"</strong> (anyone with the file can see roughly where it was taken)"]);else if(r.gps)rows.push(["GPS location","GPS block present"]);
if(r.make||r.model)rows.push(["Camera",esc(((r.make||"")+" "+(r.model||"")).trim())]);if(r.lens)rows.push(["Lens",esc(r.lens)]);if(r.date)rows.push(["Date taken",esc(r.date)]);if(r.software)rows.push(["Software",esc(r.software)]);if(r.blocks.length)rows.push(["Metadata blocks",esc(r.blocks.join(", "))]);
$("found").innerHTML=rows.length?"<p><strong>Found in this file:</strong></p><ul>"+rows.map(function(x){return"<li>"+x[0]+": "+x[1]+"</li>"}).join("")+"</ul>":"<p>No EXIF, GPS or text metadata found in this file.</p>";
$("info").textContent=f.name+" · "+kb(f.size)+".";
if(r.kind==="jpg"){var c=EX.cleanJpg(b,r.orientation||1);ready(new Blob([c],{type:"image/jpeg"}),base+"-clean.jpg","Clean copy: "+kb(c.length)+", same image quality"+(r.orientation>1?", rotation flag kept.":"."))}
else if(r.kind==="png"){var p=EX.cleanPng(b);ready(new Blob([p],{type:"image/png"}),base+"-clean.png","Clean copy: "+kb(p.length)+", same image quality.")}
else{var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){var cv=document.createElement("canvas");cv.width=im.naturalWidth;cv.height=im.naturalHeight;var x=cv.getContext("2d");x.drawImage(im,0,0);URL.revokeObjectURL(u);var t=f.type==="image/webp"||f.type==="image/gif"?"image/png":"image/jpeg";cv.toBlob(function(bl){ready(bl,base+"-clean."+(t==="image/png"?"png":"jpg"),"Redrawn and saved as "+(t==="image/png"?"PNG":"JPG")+" ("+kb(bl.size)+") with no metadata.")},t,0.95)};im.onerror=function(){URL.revokeObjectURL(u);$("info").textContent="This browser cannot open that file. Try a JPG, PNG or WebP."};im.src=u}})});
})();
</script>

## How to remove location data from a photo

1. Press **Choose a photo** and pick a JPG, PNG or WebP.
2. Read the list of what the file contains. If a GPS location appears, the photo shows where it was taken.
3. Press **Download clean photo**. The copy has no GPS, camera, date or editing software details.
4. Share the clean copy, not the original.

## What can EXIF data reveal?

| Information | Example | Why it matters |
| --- | --- | --- |
| GPS coordinates | 51.50073, -0.12463 | Can point to your home, school or workplace |
| Date and time | 2026:12:19 08:14:52 | Shows when you were somewhere |
| Camera and phone model | Apple iPhone, Google Pixel | Can link photos to the same device |
| Lens and settings | 26 mm, f/1.8, 1/120 s | Harmless on its own, but adds detail |
| Software | Photo editing app and version | Shows the photo was edited |

Location is only saved when the camera app is allowed to use it, as Apple explains in its personal safety guide. The other details are saved by most cameras every time.

## How does the cleaning work?

A JPG file is a series of blocks. The picture lives in one part and the metadata sits in separate blocks near the start. The tool copies the picture blocks byte for byte and leaves out the EXIF, XMP, IPTC and comment blocks, so nothing is re-compressed. It keeps the colour profile, because that only describes colours and keeps the photo looking the same on screen.

For PNG files it removes the eXIf, text and timestamp chunks. Other formats are redrawn on a canvas and saved fresh, and a canvas never copies metadata.

## How to stop your phone adding location

**iPhone:** Apple's guide says to go to Settings, then Privacy and Security, then Location Services, then Camera, and choose Never. To strip location from one share, tap Share, then Options at the top, and turn off Location.

**Android:** open the Camera app settings and look for an option such as location tags or save location, then turn it off. The wording varies by phone maker.

## Good to know

- Removing EXIF does not remove what is *in* the picture. Street signs, house numbers and landmarks can still give a place away, so [blur part of the image](/blur-part-of-image/) or [pixelate it](/pixelate-image/) if needed.
- Changing DPI for print writes a small EXIF block. Do that first with the [DPI changer](/change-image-dpi/), then clean the photo if you share it.
- For a smaller file as well, run the clean copy through [compress image](/compress-image/).

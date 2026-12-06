---
title: 'Passport Photo Maker: Crop to 2x2 or 35x45 mm, Free'
listTitle: Passport photo maker
description: Crop your own photo to US 2x2 inch or UK and EU 35x45 mm passport size in your browser, with a head-size guide and a 4x6 print sheet. Nothing is uploaded.
category: Tools
type: tool
appCategory: MultimediaApplication
order: 14
answer: "Choose a photo taken against a plain light wall, pick the size (US 2x2 inches, UK and EU 35x45 mm, or 35x40 mm), then zoom and move it until the head fits the guide. Download a single photo or a 4x6 inch print sheet with several copies to cut out. Everything runs in your browser, and the photo is never uploaded."
date: 2026-12-06
faq:
- q: How do I make a passport photo at home?
  a: Stand facing the camera in front of a plain white or light wall in even daylight, with someone taking the photo from about arm's length or further. Load it above, choose your country's size, line the head up with the guide and download a print sheet.
- q: Can I print a passport photo at home?
  a: Yes, if your printer can print photos and you use photo-quality paper. Print the 4x6 inch sheet at 100% or Actual size, not Fit to page, then measure one photo with a ruler before cutting.
- q: Does this tool change the background to white?
  a: No. It crops and sizes the photo but does not edit the background, because most passport offices reject photos that have been digitally altered. Take the photo against a plain wall instead.
- q: Will my photo be accepted?
  a: The tool gets the size and framing right, but acceptance also depends on lighting, expression, glasses and how recent the photo is. Check the [passport photo size guide](/passport-photo-size-guide/) and your passport office's own rules before you apply.
---

<div class="tool" id="pp">
<label>Choose a photo<input id="f" type="file" accept="image/*"></label>
<div class="row"><label>Photo size<select id="sz"><option value="us">US passport and visa: 2 x 2 in (51 x 51 mm)</option><option value="uk">UK, Ireland and Schengen: 35 x 45 mm</option><option value="ae">35 x 40 mm (UAE, check ICP rules)</option></select></label><label>Print resolution<select id="dpi"><option value="300">300 dpi</option><option value="600" selected>600 dpi</option></select></label></div>
<div class="row"><label>Zoom<input id="z" type="range" min="1" max="4" step="0.01" value="1.2"></label><label>Move left / right<input id="ox" type="range" min="-1" max="1" step="0.01" value="0"></label><label>Move up / down<input id="oy" type="range" min="-1" max="1" step="0.01" value="0"></label></div>
<p class="info" id="info">Showing a sample. Choose a photo to make your own. Nothing is uploaded.</p>
<div style="max-width:340px;margin:12px auto"><canvas id="cv" style="width:100%;height:auto;display:block;border:1px solid var(--line)"></canvas></div>
<p class="info" id="guide"></p>
<p><a class="btn" id="dl1" href="#">Download single photo (JPG)</a> <a class="btn" id="dl2" href="#">Download 4x6 in print sheet (JPG)</a></p>
</div>
<script>
var PP_SIZES={us:{w:50.8,h:50.8,hmin:25.4,hmax:34.9,label:"2 x 2 in"},uk:{w:35,h:45,hmin:29,hmax:34,label:"35 x 45 mm"},ae:{w:35,h:40,hmin:0,hmax:0,label:"35 x 40 mm"}};
function ppMmToPx(mm,dpi){return Math.round(mm/25.4*dpi)}
function ppCrop(iw,ih,aspect,zoom,ox,oy){var w,h;if(iw/ih>aspect){h=ih;w=ih*aspect}else{w=iw;h=iw/aspect}zoom=Math.max(1,zoom);w/=zoom;h/=zoom;var sx=(iw-w)/2*(1+Math.max(-1,Math.min(1,ox))),sy=(ih-h)/2*(1+Math.max(-1,Math.min(1,oy)));return{x:sx,y:sy,w:w,h:h}}
function ppBestSheet(sw,sh,pw,ph){var a=ppSheet(sw,sh,pw,ph,3),b=ppSheet(sw,sh,pw,ph,0);a.gap=3;b.gap=0;return b.count>a.count?b:a}
function ppSheet(sw,sh,pw,ph,gap){var cols=Math.floor((sw+gap)/(pw+gap)),rows=Math.floor((sh+gap)/(ph+gap));return{cols:cols,rows:rows,count:cols*rows,mx:(sw-(cols*pw+(cols-1)*gap))/2,my:(sh-(rows*ph+(rows-1)*gap))/2}}
(function(){var $=function(i){return document.getElementById(i)},cv=$("cv"),img=null,name="passport-photo";
function sample(){var c=document.createElement("canvas");c.width=900;c.height=1200;var x=c.getContext("2d");x.fillStyle="#eef0f2";x.fillRect(0,0,900,1200);x.fillStyle="#9aa6b2";x.beginPath();x.ellipse(450,520,170,225,0,0,7);x.fill();x.beginPath();x.ellipse(450,1180,360,330,0,Math.PI,0);x.fill();return c}
function cfg(){var s=PP_SIZES[$("sz").value],d=+$("dpi").value;return{s:s,dpi:d,W:ppMmToPx(s.w,d),H:ppMmToPx(s.h,d)}}
function render(ctx,W,H,s){var src=img||sample(),iw=src.naturalWidth||src.width,ih=src.naturalHeight||src.height,r=ppCrop(iw,ih,s.w/s.h,+$("z").value,+$("ox").value,+$("oy").value);ctx.fillStyle="#fff";ctx.fillRect(0,0,W,H);ctx.imageSmoothingQuality="high";ctx.drawImage(src,r.x,r.y,r.w,r.h,0,0,W,H)}
function draw(){var c=cfg(),s=c.s;cv.width=c.W;cv.height=c.H;var x=cv.getContext("2d");render(x,c.W,c.H,s);var k=c.W/s.w;x.lineWidth=Math.max(2,c.W/250);x.setLineDash([x.lineWidth*4,x.lineWidth*3]);
if(s.hmax){var top=c.H*0.1;x.strokeStyle="rgba(37,99,235,.9)";[[top,"top"],[top+s.hmin*k,"min"],[top+s.hmax*k,"max"]].forEach(function(l){x.beginPath();x.moveTo(0,l[0]);x.lineTo(c.W,l[0]);x.stroke()});x.fillStyle="rgba(37,99,235,.12)";x.fillRect(0,top+s.hmin*k,c.W,(s.hmax-s.hmin)*k);
$("guide").textContent="Guide: put the top of the head on the first line and the chin inside the shaded band. That makes the head "+s.hmin+" to "+s.hmax+" mm tall, as the "+s.label+" rules require. The guide lines are not included in the download."}
else{x.strokeStyle="rgba(37,99,235,.9)";x.beginPath();x.ellipse(c.W/2,c.H*0.47,c.W*0.3,c.H*0.37,0,0,7);x.stroke();$("guide").textContent="Guide: fill the oval with the face and head, showing the top of the shoulders. UAE rules are reported as the face filling 70 to 80% of the photo; check the current ICP requirements."}
x.setLineDash([]);x.beginPath();x.moveTo(c.W/2,0);x.lineTo(c.W/2,c.H*0.06);x.moveTo(c.W/2,c.H*0.94);x.lineTo(c.W/2,c.H);x.stroke()}
function save(canvas,suffix){canvas.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-"+suffix+".jpg";document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},"image/jpeg",.95)}
$("dl1").addEventListener("click",function(e){e.preventDefault();var c=cfg(),o=document.createElement("canvas");o.width=c.W;o.height=c.H;render(o.getContext("2d"),c.W,c.H,c.s);save(o,$("sz").value)});
$("dl2").addEventListener("click",function(e){e.preventDefault();var c=cfg(),L=ppBestSheet(152.4,101.6,c.s.w,c.s.h),k=c.dpi/25.4,o=document.createElement("canvas");o.width=ppMmToPx(152.4,c.dpi);o.height=ppMmToPx(101.6,c.dpi);var x=o.getContext("2d");x.fillStyle="#fff";x.fillRect(0,0,o.width,o.height);
var one=document.createElement("canvas");one.width=c.W;one.height=c.H;render(one.getContext("2d"),c.W,c.H,c.s);x.strokeStyle="#bbb";x.lineWidth=1;
for(var r=0;r<L.rows;r++)for(var q=0;q<L.cols;q++){var px=Math.round((L.mx+q*(c.s.w+L.gap))*k),py=Math.round((L.my+r*(c.s.h+L.gap))*k);x.drawImage(one,px,py,c.W,c.H);x.strokeRect(px-.5,py-.5,c.W+1,c.H+1)}save(o,$("sz").value+"-4x6-sheet-"+L.count)});
$("f").addEventListener("change",function(){var fl=this.files[0];if(!fl)return;name=fl.name.replace(/\.[^.]+$/,"");var rd=new FileReader();rd.onload=function(){var im=new Image();im.onload=function(){img=im;$("info").textContent=fl.name+" · editing on your device.";draw()};im.onerror=function(){$("info").textContent="This browser cannot open that file. Try a JPG or PNG."};im.src=rd.result};rd.readAsDataURL(fl)});
document.querySelectorAll("#pp input:not([type=file]),#pp select").forEach(function(i){i.addEventListener("input",draw)});draw()})();
</script>

## How to make a passport photo with this tool

1. Take the photo: face the camera straight on in front of a plain white or light wall, in even light with no shadows on your face or behind you. Keep a neutral expression with your mouth closed and both eyes open.
2. Click **Choose a photo** and pick it.
3. Choose the **photo size** for the passport or visa you need.
4. Use **Zoom** and the two **Move** sliders until the top of your head sits on the first guide line and your chin falls inside the shaded band, with your face centred on the short marks at the top and bottom.
5. Download a **single photo** for an online application or a **4x6 inch print sheet** to print at home or at a photo kiosk.

## Photo sizes in this tool

| Option | Size | Head height (chin to top of head) | Pixels at 300 dpi | Pixels at 600 dpi | Copies on a 4x6 in sheet |
| --- | --- | --- | --- | --- | --- |
| US passport and visa | 2 x 2 in (51 x 51 mm) | 1 to 1 3/8 in (25 to 35 mm) | 600 x 600 | 1200 x 1200 | 6 |
| UK, Ireland, Schengen | 35 x 45 mm | 29 to 34 mm (UK rule) | 413 x 531 | 827 x 1063 | 8 |
| 35 x 40 mm | 35 x 40 mm | Face about 70 to 80% of the photo (reported) | 413 x 472 | 827 x 945 | 8 |

The US and UK head sizes come from the [US State Department](https://travel.state.gov/en/passports/apply/help/photos.html) and [GOV.UK](https://www.gov.uk/photos-for-passports/photo-requirements). Ireland and Schengen countries use the same 35 x 45 mm print size, but their head-size rules can differ slightly, so check the issuing office. The full rules for each country, including background colour and how recent the photo must be, are in our [passport photo size guide](/passport-photo-size-guide/).

## Printing the 4x6 sheet

- Print at **100%** or **Actual size**. Fit to page shrinks the photos and they will be the wrong size.
- Use glossy or matte photo paper. Plain paper and photocopies are not accepted for US passports.
- Measure one photo with a ruler before you cut. A 2x2 photo should be exactly 2 inches, or 51 mm, on each side.
- Each copy has a thin grey cut line around it.
- Six 2x2 inch photos fill a 4x6 inch print exactly, edge to edge. Print the US sheet at a photo kiosk or with borderless printing, because a home printer's margins can trim the outer photos. The 35 mm sheets have a small border and print fine on any photo printer.

## Online applications

Some applications ask for a digital photo upload rather than prints. Download the single photo at 600 dpi, then check the pixel and file-size limits on the application page. If the file is too big, the [image compressor](/compress-image/) shrinks it without changing the pixel size, and the [resize tool](/resize-image/) can scale it to an exact width and height.

---
title: 'Image to PDF: Convert JPG and PNG to PDF Free'
listTitle: Image to PDF
description: Combine JPG, PNG or WebP images into one PDF in your browser. Choose A4, Letter or image size, set margins and page order, then download. No upload, no sign-up.
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 10
answer: "To turn images into a PDF, choose your JPG, PNG or WebP files above, put them in order, pick a page size (A4, US Letter or the image's own size) and click Create PDF. Each image becomes one page, scaled to fit with the margin you choose. The PDF is built in your browser, so your images are never uploaded."
date: 2026-12-03
faq:
- q: How do I combine multiple images into one PDF?
  a: Select all the images at once in the file picker, use the up and down buttons to set the order, then click Create PDF. Every image becomes its own page in a single file.
- q: Should I choose A4 or Letter?
  a: Use US Letter (8.5 × 11 inches) in the United States and Canada, and A4 (210 × 297 mm) in the UK, UAE and most other countries. Pick Image size if the PDF will only be viewed on screen.
- q: Why is my PDF file large?
  a: Each page stores a JPG copy of the image. Lower the quality slider to 70 or 75, or resize big phone photos first with the image resizer, and the PDF gets much smaller.
- q: Can I scan a document with my phone and turn it into a PDF here?
  a: Yes. Take a photo of each page, open this page on your phone, choose the photos and create the PDF. Crop the photos first if the edges show the table behind the paper.
---

<div class="tool" id="img2pdf">
<label>Choose images (JPG, PNG, WebP, several at once)<input id="files" type="file" accept="image/*" multiple></label>
<div class="row"><label>Page size<select id="size"><option value="a4">A4 (210 × 297 mm)</option><option value="letter">US Letter (8.5 × 11 in)</option><option value="fit">Same as image</option></select></label><label>Orientation<select id="orient"><option value="auto">Auto (match each image)</option><option value="p">Portrait</option><option value="l">Landscape</option></select></label><label>Margin<select id="margin"><option value="0">None</option><option value="18">Small</option><option value="36" selected>Normal</option></select></label><label>Image quality<input id="q" type="range" min="50" max="100" value="85"></label></div>
<div id="list"></div>
<p style="margin-top:16px"><button id="make" type="button" disabled>Create PDF</button> <a class="btn dl" id="dl" href="#" hidden download="images.pdf">Download PDF</a></p>
<p class="info" id="info">Your images stay on your device. Nothing is uploaded.</p>
</div>
<script>
(function(){var fi=document.getElementById("files"),list=document.getElementById("list"),info=document.getElementById("info"),mk=document.getElementById("make"),dl=document.getElementById("dl"),items=[];
function v(id){return document.getElementById(id).value}
function draw(){list.innerHTML="";items.forEach(function(it,k){var d=document.createElement("div");d.style.cssText="display:flex;gap:12px;align-items:center;border-top:1px solid var(--line);padding:10px 0";
var im=it.img.cloneNode();im.style.cssText="width:64px;height:64px;object-fit:contain;border:1px solid var(--line);background:#fff";var p=document.createElement("p");p.style.cssText="margin:0;flex:1;font-size:15px";p.textContent=(k+1)+". "+it.name;d.appendChild(im);d.appendChild(p);
[["↑",-1],["↓",1]].forEach(function(b){var e=document.createElement("button");e.type="button";e.textContent=b[0];e.setAttribute("aria-label",b[1]<0?"Move up":"Move down");e.style.cssText="padding:6px 12px";e.disabled=(b[1]<0&&k===0)||(b[1]>0&&k===items.length-1);e.onclick=function(){var t=items[k];items[k]=items[k+b[1]];items[k+b[1]]=t;draw()};d.appendChild(e)});list.appendChild(d)});mk.disabled=!items.length}
fi.addEventListener("change",function(){items=[];dl.hidden=true;var fs=[].slice.call(fi.files),left=fs.length;fs.forEach(function(f,i){var it={name:f.name,img:new Image()};items[i]=it;var r=new FileReader();r.onload=function(){it.img.onload=it.img.onerror=function(){if(!it.img.naturalWidth)it.bad=true;if(--left===0){items=items.filter(function(x){return !x.bad});draw();info.textContent=items.length+" image"+(items.length===1?"":"s")+" ready."}};it.img.src=r.result};r.readAsDataURL(f)})});
function enc(s){var a=new Uint8Array(s.length);for(var i=0;i<s.length;i++)a[i]=s.charCodeAt(i)&255;return a}
function jpg(img,q){var w=img.naturalWidth,h=img.naturalHeight,s=Math.min(1,3000/Math.max(w,h));w=Math.max(1,Math.round(w*s));h=Math.max(1,Math.round(h*s));var c=document.createElement("canvas");c.width=w;c.height=h;var x=c.getContext("2d");x.fillStyle="#fff";x.fillRect(0,0,w,h);x.drawImage(img,0,0,w,h);var b=atob(c.toDataURL("image/jpeg",q).split(",")[1]);return{data:enc(b),w:w,h:h}}
window.buildPdf=function(pages){var parts=[],len=0,offs=[];function put(x){if(typeof x==="string")x=enc(x);parts.push(x);len+=x.length}
var n=pages.length,kids=[];for(var k=0;k<n;k++)kids.push((3+3*k)+" 0 R");
put("%PDF-1.4\n%\xE2\xE3\xCF\xD3\n");offs[1]=len;put("1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n");offs[2]=len;put("2 0 obj\n<< /Type /Pages /Kids ["+kids.join(" ")+"] /Count "+n+" >>\nendobj\n");
pages.forEach(function(p,k){var po=3+3*k,co=po+1,io=po+2,f=function(x){return (Math.round(x*100)/100).toString()};var cs="q "+f(p.dw)+" 0 0 "+f(p.dh)+" "+f(p.x)+" "+f(p.y)+" cm /Im"+k+" Do Q";
offs[po]=len;put(po+" 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 "+f(p.pw)+" "+f(p.ph)+"] /Resources << /XObject << /Im"+k+" "+io+" 0 R >> >> /Contents "+co+" 0 R >>\nendobj\n");
offs[co]=len;put(co+" 0 obj\n<< /Length "+cs.length+" >>\nstream\n"+cs+"\nendstream\nendobj\n");
offs[io]=len;put(io+" 0 obj\n<< /Type /XObject /Subtype /Image /Width "+p.w+" /Height "+p.h+" /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length "+p.data.length+" >>\nstream\n");put(p.data);put("\nendstream\nendobj\n")});
var tot=3+3*n,xr=len,s="xref\n0 "+tot+"\n0000000000 65535 f \n";for(var i=1;i<tot;i++)s+=("000000000"+offs[i]).slice(-10)+" 00000 n \n";put(s+"trailer\n<< /Size "+tot+" /Root 1 0 R >>\nstartxref\n"+xr+"\n%%EOF\n");return new Blob(parts,{type:"application/pdf"})};
window.layoutPage=function(w,h,size,orient,m){var pw,ph;if(size==="fit"){pw=w*0.75+2*m;ph=h*0.75+2*m}else{var d=size==="a4"?[595.28,841.89]:[612,792];var land=orient==="l"||(orient==="auto"&&w>h);pw=land?d[1]:d[0];ph=land?d[0]:d[1]}
var aw=pw-2*m,ah=ph-2*m,s=Math.min(aw/w,ah/h),dw=w*s,dh=h*s;return{pw:pw,ph:ph,dw:dw,dh:dh,x:(pw-dw)/2,y:(ph-dh)/2}};
mk.addEventListener("click",function(){mk.disabled=true;info.textContent="Building PDF...";setTimeout(function(){var q=parseInt(v("q"))/100,m=parseFloat(v("margin"));
var pages=items.map(function(it){var j=jpg(it.img,q),L=layoutPage(j.w,j.h,v("size"),v("orient"),m);L.data=j.data;L.w=j.w;L.h=j.h;return L});
var b=buildPdf(pages);if(dl.href.indexOf("blob:")===0)URL.revokeObjectURL(dl.href);dl.href=URL.createObjectURL(b);dl.hidden=false;mk.disabled=false;info.textContent="PDF ready: "+pages.length+" page"+(pages.length===1?"":"s")+", "+(b.size/1024).toFixed(0)+" KB."},20)})})();
</script>

## How to convert images to PDF

1. Click **Choose images** and select one or more JPG, PNG or WebP files.
2. Use the **↑** and **↓** buttons to put the pages in the right order.
3. Pick a **page size**: A4, US Letter or the same size as each image.
4. Choose a **margin** and **orientation**. Auto turns wide images into landscape pages.
5. Click **Create PDF**, then **Download PDF**.

## Which page size should I pick?

| Option | Size | Use it for |
| --- | --- | --- |
| A4 | 210 × 297 mm | Printing in the UK, UAE, Europe and most of the world |
| US Letter | 8.5 × 11 in | Printing in the US and Canada |
| Same as image | Matches each image | Viewing on screen, portfolios, no white borders |

With A4 or Letter, each image is scaled to fit inside the margins without stretching, and centred on the page.

## How to make the PDF smaller

- Set **image quality** to 70 to 80. Text in scanned documents stays readable.
- Large phone photos are scaled down to a maximum of 3,000 pixels on the long side automatically. For email, [resize the images](/resize-image/) to about 1,600 pixels first.
- Read our guide to [reducing photo file size](/reduce-photo-file-size-guide/) for more ways to shrink images.

## Is it private?

The PDF is assembled by JavaScript inside your browser. Your images are not uploaded to any server, which makes this safe for ID scans, receipts and personal documents. Need a different format instead? Try [PNG to JPG](/png-to-jpg/) or [WebP to JPG](/webp-to-jpg/).

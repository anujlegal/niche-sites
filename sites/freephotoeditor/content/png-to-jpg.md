---
title: 'PNG to JPG Converter: Free, Batch, No Upload'
listTitle: PNG to JPG
description: Convert PNG images to JPG in your browser. Pick several files at once, choose the quality and the background for transparent areas, then download. Nothing is uploaded.
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 8
answer: "To convert PNG to JPG, choose your PNG files above, set the JPG quality (85 to 92 is a good default) and download each JPG. Transparent areas become the background colour you pick, white by default, because JPG cannot store transparency. The conversion runs in your browser, so the files never leave your device."
date: 2026-12-03
faq:
- q: Will converting PNG to JPG lose quality?
  a: JPG uses lossy compression, so a little detail is lost. At quality 90 or above the difference is hard to see in photos. Screenshots with sharp text can show slight blur around letters, so keep those as PNG if they must stay crisp.
- q: What happens to the transparent background?
  a: JPG has no transparency, so transparent pixels are filled with the background colour you choose. Pick white for documents or match the colour of the page where the image will go.
- q: Why is my JPG bigger than the PNG?
  a: Simple graphics with flat colours, like logos and icons, compress better as PNG. JPG is best for photos. If the JPG comes out larger, lower the quality or keep the original PNG.
- q: Can I convert several PNG files at once?
  a: Yes. Select multiple files in the file picker and each one gets its own download button.
---

<div class="tool" id="cv2jpg">
<label>Choose PNG images (you can pick several)<input id="files" type="file" accept="image/png,.png" multiple></label>
<div class="row"><label>JPG quality<input id="q" type="range" min="40" max="100" value="90"></label><label>Background for transparent areas<input id="bg" type="color" value="#ffffff"></label></div>
<p class="info" id="info">Your images stay on your device. Nothing is uploaded.</p>
<div id="list"></div>
</div>
<script>
(function(){var fi=document.getElementById("files"),list=document.getElementById("list"),info=document.getElementById("info"),items=[];
function conv(it){var c=document.createElement("canvas");c.width=it.img.naturalWidth;c.height=it.img.naturalHeight;var x=c.getContext("2d");x.fillStyle=document.getElementById("bg").value;x.fillRect(0,0,c.width,c.height);x.drawImage(it.img,0,0);
c.toBlob(function(b){if(!b)return;if(it.url)URL.revokeObjectURL(it.url);it.url=URL.createObjectURL(b);it.a.href=it.url;it.a.download=it.name+".jpg";it.p.textContent=it.name+".jpg · "+c.width+" × "+c.height+" px · "+(b.size/1024).toFixed(0)+" KB (was "+(it.size/1024).toFixed(0)+" KB)"},"image/jpeg",parseInt(document.getElementById("q").value)/100)}
function all(){items.forEach(conv)}
fi.addEventListener("change",function(){list.innerHTML="";items=[];var fs=[].slice.call(fi.files);info.textContent="Converting "+fs.length+" image"+(fs.length>1?"s":"")+" in your browser.";
fs.forEach(function(f){var it={name:f.name.replace(/\.[^.]+$/,""),size:f.size},d=document.createElement("div");d.style.cssText="display:flex;gap:14px;align-items:center;border-top:1px solid var(--line);padding:12px 0;flex-wrap:wrap";
it.img=new Image();it.img.style.cssText="width:96px;height:72px;object-fit:contain;background:repeating-conic-gradient(#eee 0 25%,#fff 0 50%) 0 0/12px 12px;border:1px solid var(--line)";it.p=document.createElement("p");it.p.style.cssText="margin:0;flex:1;min-width:180px;font-size:15px";it.p.textContent=f.name;
it.a=document.createElement("a");it.a.className="btn dl";it.a.textContent="Download JPG";it.a.href="#";d.appendChild(it.img);d.appendChild(it.p);d.appendChild(it.a);list.appendChild(d);items.push(it);
var r=new FileReader();r.onload=function(){it.img.onload=function(){conv(it)};it.img.onerror=function(){it.p.textContent=f.name+": this browser cannot open this file."};it.img.src=r.result};r.readAsDataURL(f)})});
document.getElementById("q").addEventListener("change",all);document.getElementById("bg").addEventListener("input",all)})();
</script>

## How to convert PNG to JPG

1. Click **Choose PNG images** and select one or more files.
2. Move the **JPG quality** slider. 90 keeps photos looking the same; 75 to 80 gives much smaller files.
3. If your PNG has a transparent background, choose the colour it should become.
4. Click **Download JPG** next to each image.

## PNG vs JPG: which should you use?

| | PNG | JPG |
| --- | --- | --- |
| Compression | Lossless | Lossy, adjustable quality |
| Transparency | Yes | No |
| Best for | Logos, icons, screenshots, text | Photos and images with gradients |
| Typical size for a photo | Large | Much smaller |

Convert to JPG when a website, form or email asks for JPG, or when a PNG photo is too big to upload. If the file is still too large after converting, run it through the [image compressor](/compress-image/) or [resize it](/resize-image/) to a smaller width.

## Is it safe to convert images here?

Yes. The converter uses your browser's built-in canvas to redraw the image and save it as JPG. No file is sent to a server, so it works for private photos and documents, and it keeps working if you go offline after the page loads.

Other formats: use the [WebP to JPG converter](/webp-to-jpg/) for WebP files, or turn several images into one document with [image to PDF](/image-to-pdf/).

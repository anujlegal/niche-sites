---
title: 'Compress Image to 100 KB, 50 KB or Any Size, Free'
listTitle: Compress to 100 KB
description: "Type a target such as 100 KB, 50 KB or 20 KB and get a JPG just under that size, automatically. Keeps the largest size and best quality that fit. No upload."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 34
answer: "To compress an image to 100 KB, open it above, type 100 in the target box and press Compress. The tool tries different JPG quality levels and, if needed, smaller dimensions until the file is just under 100 KB, keeping the best quality that fits. It works the same for 50 KB, 20 KB or 200 KB. Nothing leaves your device."
date: 2026-12-19
faq:
- q: Can I make an image exactly 100 KB?
  a: "Not to the byte, because JPG size changes in jumps as quality changes. The tool gets as close as it can below your target, usually within a few KB, which is what upload forms that say maximum 100 KB need."
- q: Is 100 KB in the form 100,000 bytes or 102,400 bytes?
  a: "It varies by site. Most computers count 1 KB as 1,024 bytes, but some forms use 1,000. Choose the 1,000 byte setting to be safe, because the file then fits both ways."
- q: Why did the tool make my image smaller in pixels?
  a: "If the lowest acceptable quality still gives a file above the target, the only way to get under it is fewer pixels. The result shows the final dimensions. A smaller target such as 20 KB usually needs this for phone photos."
- q: My form needs a minimum size too, such as 20 to 50 KB. What should I do?
  a: "Set the target to the maximum, here 50 KB. The result is normally only a little under it, so it lands inside the range. If it comes out too small, the original is already tiny, so upload it as it is."
---

<div class="tool" id="ck">
<label>Choose a photo<input id="file" type="file" accept="image/*"></label>
<p class="info" id="info" aria-live="polite">Choose a JPG, PNG, WebP or other image. Nothing is uploaded.</p>
<div class="row"><label>Target size<select id="pre"><option value="">Custom</option><option value="20">20 KB</option><option value="50">50 KB</option><option value="100" selected>100 KB</option><option value="200">200 KB</option><option value="500">500 KB</option><option value="1024">1 MB</option></select></label><label>Target (KB)<input id="kb" type="number" value="100" min="5" step="any"></label><label>1 KB means<select id="unit"><option value="1000">1,000 bytes (safest)</option><option value="1024">1,024 bytes</option></select></label></div>
<div class="row"><label>Format<select id="fmt"><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select></label><label>Max width or height (px, optional)<input id="max" type="number" value="" min="50" step="1" placeholder="keep original"></label></div>
<p><button type="button" id="go">Compress</button></p>
<img id="prev" alt="Compressed image preview" style="max-width:100%;max-height:420px;display:none;border:1px solid var(--line);margin:12px 0">
<div class="result" id="out" aria-live="polite"></div>
<a class="btn" id="dl" href="#" style="display:none">Download compressed image</a>
</div>
<script>
var CK={
// find the best quality and size under the byte limit; size(q, scale) returns a promise of the byte count
fit:function(size,limit,opt){opt=opt||{};var qMin=opt.qMin||0.35,qMax=opt.qMax||0.95,steps=opt.steps||7,minScale=opt.minScale||0.02;
function best(scale){var lo=qMin,hi=qMax,found=null,i=0;
function step(){if(i++>=steps)return Promise.resolve(found);var q=(lo+hi)/2;return size(q,scale).then(function(n){if(n<=limit){found={q:q,scale:scale,bytes:n};lo=q}else hi=q;return step()})}
return size(qMax,scale).then(function(n){if(n<=limit)return{q:qMax,scale:scale,bytes:n};return size(qMin,scale).then(function(m){if(m>limit)return{over:m};found={q:qMin,scale:scale,bytes:m};return step()})})}
function tryScale(scale,tries){return best(scale).then(function(r){if(!r.over)return r;if(tries>12||scale<=minScale)return null;return size(0.7,scale).then(function(n){return tryScale(Math.max(minScale,scale*Math.min(0.95,Math.sqrt(limit/n)*0.97)),tries+1)})})}
return tryScale(1,0)}};
(function(){var $=function(i){return document.getElementById(i)},img=null,name="image",url=null,busy=false;
function kb(n){return n<1048576?(n/1024).toFixed(1)+" KB":(n/1048576).toFixed(2)+" MB"}
$("pre").addEventListener("input",function(){if(this.value)$("kb").value=this.value});$("kb").addEventListener("input",function(){$("pre").value=""});
$("file").addEventListener("change",function(){var f=this.files[0];if(!f)return;var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){img=im;name=f.name.replace(/\.[^.]+$/,"");$("info").textContent=f.name+" · "+im.naturalWidth+" × "+im.naturalHeight+" px · "+kb(f.size)+". Set a target and press Compress.";$("info").dataset.size=f.size;$("out").textContent="";$("dl").style.display="none";$("prev").style.display="none"};im.onerror=function(){URL.revokeObjectURL(u);$("info").textContent="This browser cannot open that file. Try a JPG, PNG or WebP."};im.src=u});
function render(q,scale,type){var W=img.naturalWidth,H=img.naturalHeight,m=parseInt($("max").value)||0,k=m?Math.min(1,m/Math.max(W,H)):1;k*=scale;var c=document.createElement("canvas");c.width=Math.max(1,Math.round(W*k));c.height=Math.max(1,Math.round(H*k));var x=c.getContext("2d");x.fillStyle="#fff";x.fillRect(0,0,c.width,c.height);x.drawImage(img,0,0,c.width,c.height);
return new Promise(function(res){c.toBlob(function(b){res({blob:b,w:c.width,h:c.height})},type,q)})}
$("go").addEventListener("click",function(){if(busy)return;if(!img){$("out").textContent="Choose a photo first.";return}var limit=Math.floor((parseFloat($("kb").value)||0)*(+$("unit").value)),type=$("fmt").value;if(limit<2000){$("out").textContent="Set a target of at least 2 KB.";return}
busy=true;$("go").disabled=true;$("out").textContent="Compressing…";var cache={};
function size(q,s){var key=q.toFixed(4)+"|"+s.toFixed(5);if(cache[key])return Promise.resolve(cache[key].blob.size);return render(q,s,type).then(function(r){cache[key]=r;return r.blob.size})}
CK.fit(size,limit).then(function(r){busy=false;$("go").disabled=false;if(!r){$("out").textContent="Could not get this image under the target. Try a larger target.";return}
var hit=cache[r.q.toFixed(4)+"|"+r.scale.toFixed(5)],orig=+$("info").dataset.size;if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(hit.blob);$("prev").src=url;$("prev").style.display="";
$("out").innerHTML="New size<span class=big>"+kb(hit.blob.size)+"</span>"+hit.blob.size.toLocaleString("en-US")+" bytes, limit "+limit.toLocaleString("en-US")+" bytes · "+hit.w+" × "+hit.h+" px · quality "+Math.round(r.q*100)+"%"+(orig&&hit.blob.size>orig?"<br>Note: this is larger than your original ("+kb(orig)+"), which already fits. Upload the original instead.":"");
var a=$("dl");a.href=url;a.download=name+"-"+Math.round(limit/(+$("unit").value))+"kb."+(type==="image/webp"?"webp":"jpg");a.style.display=""})});
})();
</script>

## How to compress an image to 100 KB

1. Press **Choose a photo** and pick your image.
2. Pick **100 KB** from the list, or type any target in KB.
3. Leave **1 KB means** on 1,000 bytes unless the form says otherwise.
4. Press **Compress**. The result shows the new size in KB and bytes, the dimensions and the quality used.
5. Press **Download compressed image**.

## How the automatic compression works

JPG quality and file size move together, but not in a straight line. The tool:

1. Saves the photo at high quality (95%). If that already fits, you get the best possible result.
2. Otherwise it searches between 35% and 95% quality, halving the gap each time, to find the highest quality that still fits.
3. If even 35% is too big, it scales the width and height down so that a medium quality of about 70% would fit, then searches again. That keeps the picture clean rather than blocky.

Quality below about 35% leaves visible blocks, so cutting pixels gives a cleaner result than going lower. For control over every setting yourself, use the slider version in [compress image](/compress-image/).

## How small can a photo get before it looks bad?

It depends on the picture more than the number. Busy photos with lots of fine detail, such as leaves, gravel or a crowd, need more bytes per pixel, so the tool has to shrink them further to hit the same target. Plain photos, such as a face against a white wall or a scanned page, stay large and sharp at 100 KB. If the result looks too small, raise the target or crop away background first.

## KB, kB and KiB: which one does the form mean?

A kilobyte is 1,000 bytes in the metric sense, while many computers, including Windows, count 1,024 bytes and still call it KB. A file of 101,000 bytes is 98.6 KB in Windows but 101 KB to a form that counts in thousands, and that form would reject it. Targeting 1,000 byte kilobytes keeps you safe either way.

## Tips

- **Crop first.** Removing empty background with the [crop tool](/crop-image/) keeps more detail in what is left.
- **Passport and visa photos** often have both a size limit and a pixel size. Make the photo with the [passport photo maker](/passport-photo-maker/), then compress it here.
- **PNG screenshots** turn into JPGs here, which is much smaller. If you need PNG, [resize the image](/resize-image/) instead.
- **Privacy:** the canvas redraw drops EXIF data, including GPS location. To clean a photo without shrinking it, use [remove EXIF data](/remove-exif-data/).

---
title: 'Black and White Photo Converter: Free, With Color Filters'
listTitle: Black and white converter
description: "Turn a color photo black and white with red, green or blue filter looks, contrast, grain and warm tones. Or make pure black and white line art. No upload."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 27
answer: "To convert a photo to black and white, open it above and choose a look. Natural suits most pictures, Red filter darkens blue skies, and Green filter keeps leaves light. Then raise the contrast a little and download. For stencils, scans and line drawings, choose Pure black and white, which removes every shade of grey."
date: 2026-12-17
faq:
- q: What is the difference between grayscale and black and white?
  a: "Grayscale has many shades of grey, and it is what people usually mean by a black and white photo. Pure black and white has only two values, so it looks like a photocopy or a stamp."
- q: Can I turn a black and white photo back into color?
  a: "Not from the converted file, because the color information is gone. Your original is never changed by this tool, so keep it."
- q: Does black and white make the file smaller?
  a: "Often a little. A JPG still stores the same number of pixels, but there is less color detail to save. To cut the size properly, reduce the dimensions or the quality."
- q: Will it print without a color tint?
  a: "The Neutral tone has equal red, green and blue in every pixel. Some printers still mix color inks to make grey, so choose the black ink or grayscale option in the print settings."
---

<div class="tool" id="bw">
<label>Choose a photo<input id="file" type="file" accept="image/*"></label>
<p class="info" id="info" aria-live="polite">Showing a sample image. Nothing is uploaded.</p>
<canvas id="view" role="img" aria-label="Black and white preview" style="max-width:100%;max-height:520px;height:auto;display:block;border:1px solid var(--line);margin:12px 0"></canvas>
<p><button type="button" id="cmp" aria-pressed="false">Show original</button></p>
<div class="row"><label>Look<select id="look"><option value="natural">Natural</option><option value="red">Red filter (dark sky)</option><option value="yellow">Yellow filter (gentle)</option><option value="green">Green filter (light leaves)</option><option value="blue">Blue filter (old film)</option><option value="pure">Pure black and white</option></select></label><label>Tone<select id="tone"><option value="n">Neutral</option><option value="w">Warm</option><option value="c">Cool</option></select></label></div>
<div class="row"><label id="lc">Contrast<input id="c" type="range" min="-50" max="80" value="10"></label><label id="lb">Brightness<input id="b" type="range" min="-60" max="60" value="0"></label><label id="lg">Film grain<input id="g" type="range" min="0" max="40" value="0"></label><label id="lt" style="display:none">Cut-off point<input id="t" type="range" min="1" max="254" value="128"></label></div>
<div class="row"><label>Download as<select id="fmt"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option></select></label></div>
<a class="btn" id="dl" href="#">Download photo</a>
</div>
<script>
// share of red, green and blue that makes up the grey value
var BW_MIX={natural:[0.299,0.587,0.114],red:[0.85,0.2,-0.05],yellow:[0.5,0.5,0],green:[0.1,0.85,0.05],blue:[0.05,0.2,0.75],pure:[0.299,0.587,0.114]};
function bwGrey(r,g,b,m){return Math.min(255,Math.max(0,m[0]*r+m[1]*g+m[2]*b))}
function bwCurve(con,bri){var L=new Uint8ClampedArray(256),k=con>=0?1+con/50:1+con/100;for(var i=0;i<256;i++)L[i]=Math.round((i-128)*k+128+bri);return L}
function bwTone(t){return t==="w"?[1,0.95,0.86]:t==="c"?[0.9,0.96,1]:[1,1,1]}
function bwRender(d,o){var m=BW_MIX[o.look],L=bwCurve(o.con,o.bri),T=bwTone(o.tone),s=12345;for(var i=0;i<d.length;i+=4){var v=bwGrey(d[i],d[i+1],d[i+2],m);if(o.look==="pure")v=v>=o.cut?255:0;else{v=L[Math.round(v)];if(o.grain){s=(s*1103515245+12345)&0x7fffffff;v+=((s>>8&1023)/1023-0.5)*o.grain*2}}
v=Math.min(255,Math.max(0,v));if(T[0]===1&&T[1]===1&&T[2]===1)d[i]=d[i+1]=d[i+2]=Math.round(v);else for(var c=0;c<3;c++)d[i+c]=Math.round(v*(T[c]+(1-T[c])*Math.pow(v/255,3)))}return d}
// cut-off that best splits dark from light (Otsu's method)
function bwAuto(d){var h=new Float64Array(256),n=0,sum=0,i;for(i=0;i<d.length;i+=4){var v=Math.round(bwGrey(d[i],d[i+1],d[i+2],BW_MIX.pure));h[v]++;n++;sum+=v}var w=0,sb=0,best=-1,at=128,end=128;for(i=0;i<255;i++){w+=h[i];if(!w)continue;if(w===n)break;sb+=i*h[i];var a=sb/w-(sum-sb)/(n-w),q=w*(n-w)*a*a;if(q>best*1.0000001){best=q;at=end=i}else if(q>=best*0.9999999)end=i}return Math.round((at+end)/2)+1}
(function(){var $=function(i){return document.getElementById(i)},v=$("view"),x=v.getContext("2d",{willReadFrequently:true}),base=null,name="photo",show=false,wait=0;
function opts(){return{look:$("look").value,tone:$("tone").value,con:+$("c").value,bri:+$("b").value,grain:+$("g").value,cut:+$("t").value}}
function draw(){if(!base)return;var p=$("look").value==="pure";["lc","lb","lg"].forEach(function(i){$(i).style.display=p?"none":""});$("lt").style.display=p?"":"none";var im=new ImageData(new Uint8ClampedArray(base.data),v.width,v.height);if(!show)bwRender(im.data,opts());x.putImageData(im,0,0)}
function later(){if(!wait)wait=requestAnimationFrame(function(){wait=0;draw()})}
function load(s,w,h){var k=Math.min(1,Math.sqrt(16e6/(w*h)));v.width=Math.max(1,Math.round(w*k));v.height=Math.max(1,Math.round(h*k));x.fillStyle="#fff";x.fillRect(0,0,v.width,v.height);x.drawImage(s,0,0,v.width,v.height);base=x.getImageData(0,0,v.width,v.height);$("t").value=bwAuto(base.data);orig(false);return k}
function orig(on){show=on;$("cmp").textContent=on?"Show black and white":"Show original";$("cmp").setAttribute("aria-pressed",on);draw()}
$("cmp").addEventListener("click",function(){orig(!show)});
["look","tone","c","b","g","t"].forEach(function(i){$(i).addEventListener("input",function(){if(show)orig(false);later()})});
$("file").addEventListener("change",function(){var f=this.files[0];if(!f)return;var im=new Image(),u=URL.createObjectURL(f);im.onload=function(){name=f.name.replace(/\.[^.]+$/,"");var k=load(im,im.naturalWidth,im.naturalHeight);URL.revokeObjectURL(u);$("info").textContent=f.name+" · "+im.naturalWidth+" × "+im.naturalHeight+" px"+(k<1?", reduced to "+v.width+" × "+v.height+" px":"")+". Edited on your device."};im.onerror=function(){URL.revokeObjectURL(u);$("info").textContent="This browser cannot open that file. Try a JPG, PNG or WebP."};im.src=u});
$("dl").addEventListener("click",function(e){e.preventDefault();if(show)orig(false);else draw();var f=$("fmt").value;v.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=name+"-black-and-white."+(f==="image/png"?"png":"jpg");document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},f,0.92)});
var s=document.createElement("canvas");s.width=1000;s.height=620;var c=s.getContext("2d"),g=c.createLinearGradient(0,0,0,400);g.addColorStop(0,"#2f7fd0");g.addColorStop(1,"#bfe0f5");c.fillStyle=g;c.fillRect(0,0,1000,620);c.fillStyle="#fff";[[200,120,60],[260,100,75],[330,125,55],[700,180,50],[760,165,62],[820,185,45]].forEach(function(q){c.beginPath();c.arc(q[0],q[1],q[2],0,7);c.fill()});c.fillStyle="#4f9d4a";c.beginPath();c.ellipse(250,640,520,230,0,0,7);c.fill();c.fillStyle="#3b7d3a";c.beginPath();c.ellipse(850,660,480,200,0,0,7);c.fill();c.fillStyle="#f3ead7";c.fillRect(430,330,180,150);c.fillStyle="#c0392b";c.beginPath();c.moveTo(405,335);c.lineTo(520,240);c.lineTo(635,335);c.fill();c.fillStyle="#6b4226";c.fillRect(500,400,42,80);c.fillStyle="#f2c230";c.fillRect(555,370,32,32);load(s,1000,620)})();
</script>

## How to make a photo black and white

1. Open a JPG, PNG or WebP with **Choose a photo**.
2. Try each **Look** and stop at the one that separates the subject from the background.
3. Nudge **Contrast** up until the darkest areas are close to black.
4. Press **Show original** to compare, then **Download photo**.

## Which black and white look should you choose?

Two colors that look very different, such as red and green, can turn into the same grey. The looks fix that by giving more weight to one color, as photographers do with colored glass over the lens.

| Look | What it does | Good for |
| --- | --- | --- |
| Natural | Weights colors close to how bright they appear | Most photos |
| Red filter | Darkens blue, lightens red | Skies, buildings, smoother skin |
| Yellow filter | Slightly darker sky | Landscapes, portraits |
| Green filter | Lightens leaves, darkens reds | Gardens, forests |
| Blue filter | Lightens sky, darkens skin and reds | An old film look |
| Pure black and white | Only black and white, no greys | Stencils, stamps, scanned text |

You can see it in the sample picture. The red roof turns light grey with the red filter and very dark with the blue one.

## How is the grey value worked out?

Natural uses 30% of the red value, 59% of the green and 11% of the blue, rounded. Green counts most because our eyes are most sensitive to it. A pure red pixel (255, 0, 0) becomes 76, a pure green one becomes 150 and a pure blue one becomes 29, on a scale from 0 to 255.

A quick desaturate often averages the three colors equally, which would give all three the same grey of 85. That is why it can look flat.

## How to make pure black and white line art

1. Choose **Pure black and white**. The tool sets a starting cut-off from your picture.
2. Move **Cut-off point** right to turn more of it black, or left for more white.
3. Download as **PNG**, which keeps hard edges clean.

Shaded drawings lose their soft areas this way, so photograph them in even light. For a signature with a see-through background, use [signature to transparent PNG](/signature-to-transparent-png/).

## Tips for better black and white photos

- Look for **shapes, texture and strong light**. A picture that relies on color can turn dull.
- Add **grain** of about 10 to 15 to hide noise in a photo taken at night.
- Use the **Warm** tone for family pictures and **Neutral** for documents and printing.

For sepia, saturation and blur, open the [photo filters](/photo-filters/). To frame the result, [add a border](/add-border-to-photo/), and before emailing it, [compress the image](/compress-image/).

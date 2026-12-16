---
title: 'Mirror Text Generator: Flip Text for Iron-On Transfers'
listTitle: Mirror text
description: "Type your words and download them as a mirror image PNG for iron-on transfers, stamps and window signs. Also makes backwards and upside-down text to copy."
category: Tools
type: tool
appCategory: MultimediaApplication
featured: true
order: 22
answer: "To mirror text, type it above, keep the direction on Left to right, choose a font and color, then download the PNG. The letters come out reversed, so they read correctly once ironed on or seen from behind. Mirror your design for light-fabric transfer paper, but not for dark-fabric paper, according to Avery."
date: 2026-12-16
faq:
- q: Do I need to mirror text for iron-on vinyl?
  a: "With heat transfer vinyl that you cut from the back, yes, the design is normally mirrored. Printable dark-fabric sheets are not. Check the sheet that came with your material before you cut or print."
- q: Can I copy and paste mirrored text?
  a: "Not true mirrored letters, because most have no matching character. That is why this tool gives you a picture. You can copy the backwards version, which reverses the order, or the upside-down version."
- q: How do I mirror text in a photo or logo I already have?
  a: "Open the picture in the rotate and flip tool on this site, tick Flip horizontal and download it."
- q: What size is the download?
  a: "The PNG is cropped to your text with a small margin. At the default letter height of 300 pixels, capital letters print roughly 0.7 inches tall at 300 DPI. Raise the size for bigger prints."
sources:
- title: 'Avery: How to mirror text and images for light T-shirt transfers (checked Dec 2026)'
  url: https://www.avery.com/help/article/how-to-mirror-text-and-images-for-light-t-shirt-transfers
- title: 'Avery: Does the image reverse for dark T-shirt transfers? (checked Dec 2026)'
  url: https://www.avery.com/help/article/does-the-image-reverse-for-dark-t-shirt-transfers
---

<div class="tool" id="mir">
<label>Your text<textarea id="txt" rows="2" maxlength="300">Happy Dogs Club</textarea></label>
<div class="row"><label>Flip<select id="dir"><option value="h">Left to right (mirror)</option><option value="v">Top to bottom</option><option value="b">Both (upside down)</option><option value="n">No flip</option></select></label><label>Font<select id="font"><option value="Arial, Helvetica, sans-serif">Sans</option><option value="Impact, 'Arial Black', sans-serif">Heavy</option><option value="Georgia, 'Times New Roman', serif">Serif</option><option value="'Courier New', Courier, monospace">Typewriter</option><option value="'Brush Script MT', 'Segoe Script', cursive">Script</option></select></label><label>Text size (px)<input id="size" type="number" value="300" min="20" max="1000" step="10"></label></div>
<div class="row"><label>Text color<input id="col" type="color" value="#1d3557" style="height:46px;padding:4px"></label><label>Background<select id="bgm"><option value="none">Transparent</option><option value="col">Solid color</option></select></label><label>Background color<input id="bg" type="color" value="#ffffff" style="height:46px;padding:4px"></label></div>
<label style="text-transform:none;letter-spacing:0;font-weight:500"><input id="bold" type="checkbox" checked style="width:auto;margin-right:6px">Bold</label>
<canvas id="cv" role="img" aria-label="Flipped text preview" style="max-width:100%;max-height:420px;display:block;margin:14px 0 6px;border:1px solid var(--line);background:repeating-conic-gradient(#eee 0 25%,#fff 0 50%) 0 0/16px 16px"></canvas>
<p class="info" id="info"></p>
<p><button type="button" id="save">Download PNG</button></p>
<label>Backwards text to copy<textarea id="back" rows="2" readonly></textarea></label>
<label>Upside-down text to copy<textarea id="up" rows="2" readonly></textarea></label>
</div>
<script>
var UP={a:"ɐ",b:"q",c:"ɔ",d:"p",e:"ǝ",f:"ɟ",g:"ƃ",h:"ɥ",i:"ᴉ",j:"ɾ",k:"ʞ",l:"l",m:"ɯ",n:"u",o:"o",p:"d",q:"b",r:"ɹ",s:"s",t:"ʇ",u:"n",v:"ʌ",w:"ʍ",x:"x",y:"ʎ",z:"z","1":"Ɩ","2":"ᄅ","3":"Ɛ","4":"ㄣ","5":"ϛ","6":"9","7":"ㄥ","8":"8","9":"6","0":"0",".":"˙",",":"'","'":",","?":"¿","!":"¡","(":")",")":"(","[":"]","]":"[","<":">",">":"<","&":"⅋","_":"‾"};
function letters(s){return window.Intl&&Intl.Segmenter?Array.from(new Intl.Segmenter().segment(s),function(x){return x.segment}):Array.from(s)}
function backwards(s){return s.split("\n").map(function(l){return letters(l).reverse().join("")}).join("\n")}
function upsideDown(s){return s.split("\n").reverse().map(function(l){return letters(l).reverse().map(function(c){return UP[c]||UP[c.toLowerCase()]||c}).join("")}).join("\n")}
(function(){var $=function(i){return document.getElementById(i)},cv=$("cv");
function draw(){var t=$("txt").value.replace(/\s+$/,""),size=Math.min(1000,Math.max(20,parseFloat($("size").value)||300)),x=cv.getContext("2d"),lines=t.split("\n"),font=function(s){return($("bold").checked?"bold ":"")+s+"px "+$("font").value};
$("back").value=backwards(t);$("up").value=upsideDown(t);$("save").disabled=!t.trim();$("bg").disabled=$("bgm").value==="none";
if(!t.trim()){cv.width=600;cv.height=120;$("info").textContent="Type some text to see it flipped.";return}
function size2(s){x.font=font(s);var l=0,r=0,up=0,dn=0;lines.forEach(function(q){var m=x.measureText(q);l=Math.max(l,m.actualBoundingBoxLeft);r=Math.max(r,m.actualBoundingBoxRight,m.width);up=Math.max(up,m.actualBoundingBoxAscent);dn=Math.max(dn,m.actualBoundingBoxDescent)});var pad=Math.ceil(s*0.12);return{l:l,up:up,pad:pad,w:Math.ceil(l+r+pad*2),h:Math.ceil(up+dn+(lines.length-1)*s*1.2+pad*2)}}
var m=size2(size),cut=false;if(m.w>8000||m.h>8000){size=Math.floor(size*8000/Math.max(m.w,m.h));m=size2(size);cut=true}
cv.width=m.w;cv.height=m.h;if($("bgm").value==="col"){x.fillStyle=$("bg").value;x.fillRect(0,0,m.w,m.h)}
var d=$("dir").value,fx=d==="h"||d==="b",fy=d==="v"||d==="b";x.save();x.translate(fx?m.w:0,fy?m.h:0);x.scale(fx?-1:1,fy?-1:1);x.font=font(size);x.fillStyle=$("col").value;x.textBaseline="alphabetic";lines.forEach(function(q,i){x.fillText(q,m.pad+m.l,m.pad+m.up+i*size*1.2)});x.restore();
$("info").textContent=m.w+" × "+m.h+" px, or "+(m.w/300).toFixed(1)+" × "+(m.h/300).toFixed(1)+" inches when printed at 300 DPI."+(cut?" Text size was reduced to "+size+" px to fit.":"")}
document.querySelectorAll("#mir textarea:not([readonly]),#mir input,#mir select").forEach(function(i){i.addEventListener("input",draw)});
document.querySelectorAll("#mir textarea[readonly]").forEach(function(i){i.addEventListener("focus",function(){i.select()})});
$("save").addEventListener("click",function(){cv.toBlob(function(b){if(!b)return;var a=document.createElement("a"),u=URL.createObjectURL(b);a.href=u;a.download="mirror-text.png";document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},5000)},"image/png")});draw()})();
</script>

## How to make mirror image text

1. Type your words. Press Enter for a new line.
2. Leave **Flip** on **Left to right (mirror)**.
3. Pick the font, size and color.
4. Click **Download PNG** and place it in your document or print it.

The background is transparent unless you choose a solid color, so only the letters print.

## Do you need to mirror text for iron-on transfers?

It depends on the paper. You place light-fabric sheets face down, so the print flips when it goes on the shirt. You place dark-fabric sheets face up.

| Transfer type | Mirror it? | Why |
| --- | --- | --- |
| Paper for white and light fabric | Yes | The printed side goes face down |
| Paper for dark fabric | No | The sheet goes on image side up |

Avery gives the same advice for its own sheets and adds a useful warning. Its Design & Print templates for light transfers already reverse the design in the PDF. Some printers also have a **Mirror Image** or **Reverse Printing** setting. Only flip it **once**. If you use this tool, turn those settings off, or the text will end up back the normal way round and read backwards on the shirt.

Print one copy on plain paper first. If you can read it in a mirror, it is ready for a light-fabric sheet.

## Other uses for mirrored text

- **Window signs.** Stick mirrored text on the inside of the glass so people outside can read it.
- **Stamps and lino prints.** The carved block must be a mirror image of the print.
- **Vehicle fronts.** Reversed lettering reads correctly in another driver's rear-view mirror, as on some ambulances.
- **Puzzles and treasure hunts.** Print a clue that needs a mirror to read.

## Mirrored, backwards and upside down: what is the difference?

| Style | What changes | Can you copy and paste it? |
| --- | --- | --- |
| Mirrored | Each letter and the order are reversed | No, download the image |
| Backwards | Only the order: "Hello" becomes "olleH" | Yes |
| Upside down | The line is turned 180 degrees | Yes, using lookalike characters |

Upside-down text borrows symbols from other alphabets. Capitals turn into small letters, some older devices may show empty boxes, and screen readers cannot read it properly. Use it for fun, not for anything important.

## What to do next

- Flip a logo or picture with the [rotate and flip tool](/rotate-flip-image/).
- Set the print size of your PNG with [change image DPI](/change-image-dpi/).
- Want the words on top of a photo instead? Use [add text to photo](/add-text-to-photo/).

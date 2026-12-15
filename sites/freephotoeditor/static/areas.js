// Draw areas on a photo, then blur, pixelate or cover them. Runs fully in the browser.
(function(root){
// Three box-blur passes on premultiplied RGBA. d: Uint8ClampedArray, changed in place.
function blurData(d,w,h,r){r=Math.max(1,Math.round(r));var n=w*h,a=new Float32Array(n*4),b=new Float32Array(n*4),i,c;
for(i=0;i<n;i++){var al=d[i*4+3]/255;a[i*4]=d[i*4]*al;a[i*4+1]=d[i*4+1]*al;a[i*4+2]=d[i*4+2]*al;a[i*4+3]=d[i*4+3]}
function pass(src,dst,len,lines,step,jump){var win=2*r+1;for(var l=0;l<lines;l++){var base=l*jump;for(c=0;c<4;c++){var sum=0,k;for(k=-r;k<=r;k++)sum+=src[(base+Math.min(len-1,Math.max(0,k))*step)*4+c];
for(k=0;k<len;k++){dst[(base+k*step)*4+c]=sum/win;sum+=src[(base+Math.min(len-1,k+r+1)*step)*4+c]-src[(base+Math.max(0,k-r)*step)*4+c]}}}}
for(var p=0;p<3;p++){pass(a,b,w,h,1,w);pass(b,a,h,w,w,1)}
for(i=0;i<n;i++){var A=a[i*4+3],f=A>0?255/A:0;d[i*4]=a[i*4]*f;d[i*4+1]=a[i*4+1]*f;d[i*4+2]=a[i*4+2]*f;d[i*4+3]=A}return d}
// Replace every block with its average colour.
function pixelateData(d,w,h,block){block=Math.max(1,Math.round(block));for(var by=0;by<h;by+=block)for(var bx=0;bx<w;bx+=block){var s=[0,0,0,0],n=0,x,y,i,ye=Math.min(h,by+block),xe=Math.min(w,bx+block);
for(y=by;y<ye;y++)for(x=bx;x<xe;x++){i=(y*w+x)*4;var al=d[i+3];s[0]+=d[i]*al;s[1]+=d[i+1]*al;s[2]+=d[i+2]*al;s[3]+=al;n++}
var t=s[3]||1,R=s[0]/t,G=s[1]/t,B=s[2]/t,A=s[3]/n;for(y=by;y<ye;y++)for(x=bx;x<xe;x++){i=(y*w+x)*4;d[i]=R;d[i+1]=G;d[i+2]=B;d[i+3]=A}}return d}
if(typeof module!=='undefined'&&module.exports){module.exports={blurData:blurData,pixelateData:pixelateData};return}
var el=document.querySelector('[data-areas]');if(!el)return;var mode=el.getAttribute('data-areas');
var $=function(n){return el.querySelector('[name='+n+']')},view=el.querySelector('canvas'),info=el.querySelector('.info'),dim=el.querySelector('.dim');
var src=null,name='photo',type='',areas=[],drag=null,fx=null,fxKey='';
function mk(w,h){var c=document.createElement('canvas');c.width=Math.max(1,Math.round(w));c.height=Math.max(1,Math.round(h));return c}
function sample(){var c=mk(1200,800),x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,800);g.addColorStop(0,'#8ec5fc');g.addColorStop(.62,'#f6e7cb');g.addColorStop(.63,'#6b7280');g.addColorStop(1,'#4b5563');x.fillStyle=g;x.fillRect(0,0,1200,800);
x.fillStyle='#c0392b';x.beginPath();x.moveTo(260,560);x.lineTo(300,440);x.lineTo(440,420);x.lineTo(520,310);x.lineTo(780,310);x.lineTo(870,420);x.lineTo(960,450);x.lineTo(980,560);x.closePath();x.fill();x.fillStyle='#dbeafe';x.fillRect(540,335,100,85);x.fillRect(660,335,110,85);
x.fillStyle='#111827';[[390,570],[850,570]].forEach(function(p){x.beginPath();x.arc(p[0],p[1],62,0,7);x.fill()});x.fillStyle='#fff';x.fillRect(520,500,200,60);x.fillStyle='#111';x.font='bold 42px Arial,sans-serif';x.textAlign='center';x.fillText('SAMPLE',620,545);return c}
function W(){return src.naturalWidth||src.width}function H(){return src.naturalHeight||src.height}
function strength(){return Math.max(1,Math.min(W(),H())*parseFloat($('s').value)/100)}
function blurred(canvas,r){var k=Math.max(1,r/5),s=mk(canvas.width/k,canvas.height/k),x=s.getContext('2d',{willReadFrequently:true});x.imageSmoothingQuality='high';x.drawImage(canvas,0,0,s.width,s.height);var D=x.getImageData(0,0,s.width,s.height);blurData(D.data,s.width,s.height,r/k/1.5);x.putImageData(D,0,0);return s}
function effect(){var st=$('style').value,key=st+'|'+$('s').value+'|'+($('col')?$('col').value:'');if(fx&&key===fxKey)return fx;var w=W(),h=H(),c=mk(w,h),x=c.getContext('2d');
if(st==='solid'){x.fillStyle=$('col').value;x.fillRect(0,0,w,h)}else{x.drawImage(src,0,0);if(st==='pixel'){var D=x.getImageData(0,0,w,h);pixelateData(D.data,w,h,strength());x.putImageData(D,0,0)}
else{var b=blurred(c,strength());x.clearRect(0,0,w,h);x.imageSmoothingQuality='high';x.drawImage(b,0,0,w,h)}}
fx=c;fxKey=key;return c}
function path(x,a){if(a.oval)x.ellipse(a.x+a.w/2,a.y+a.h/2,a.w/2,a.h/2,0,0,7);else x.rect(a.x,a.y,a.w,a.h)}
function compose(){var w=W(),h=H(),out=mk(w,h),x=out.getContext('2d'),where=$('where').value,list=drag&&drag.w>2&&drag.h>2?areas.concat([drag]):areas;
if(where==='all'){x.drawImage(effect(),0,0);return out}
x.drawImage(src,0,0);if(!list.length)return out;
var m=mk(w,h),mx=m.getContext('2d');mx.fillStyle='#000';list.forEach(function(a){mx.beginPath();path(mx,a);mx.fill()});
if($('soft')&&$('soft').value==='1'){var sm=blurred(m,Math.max(2,Math.min(w,h)*.015));mx.clearRect(0,0,w,h);mx.imageSmoothingQuality='high';mx.drawImage(sm,0,0,w,h)}
mx.globalCompositeOperation=where==='out'?'source-out':'source-in';mx.drawImage(effect(),0,0);
if(where==='out'){x.drawImage(m,0,0)}else x.drawImage(m,0,0);return out}
function draw(){var out=compose(),s=Math.min(1,1600/Math.max(out.width,out.height));view.width=Math.round(out.width*s);view.height=Math.round(out.height*s);var x=view.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(out,0,0,view.width,view.height);
if($('where').value!=='all'){x.lineWidth=Math.max(1.5,view.width/500);x.setLineDash([8,6]);areas.concat(drag?[drag]:[]).forEach(function(a){x.beginPath();path(x,{x:a.x*s,y:a.y*s,w:a.w*s,h:a.h*s,oval:a.oval});x.strokeStyle='rgba(255,255,255,.95)';x.lineDashOffset=0;x.stroke();x.strokeStyle='rgba(20,20,20,.9)';x.lineDashOffset=7;x.stroke()})}
view.style.cursor=$('where').value==='all'?'default':'crosshair';
dim.textContent='Output: '+out.width+' × '+out.height+' px · '+($('where').value==='all'?'whole photo':areas.length+' area'+(areas.length===1?'':'s')+' marked')}
var queued=false;function ask(){if(queued)return;queued=true;requestAnimationFrame(function(){queued=false;draw()})}
function pt(e){var r=view.getBoundingClientRect();return{x:Math.min(1,Math.max(0,(e.clientX-r.left)/r.width))*W(),y:Math.min(1,Math.max(0,(e.clientY-r.top)/r.height))*H()}}
var start=null;
view.addEventListener('pointerdown',function(e){if($('where').value==='all')return;e.preventDefault();view.setPointerCapture(e.pointerId);start=pt(e);drag={x:start.x,y:start.y,w:0,h:0,oval:$('shape').value==='oval'}});
view.addEventListener('pointermove',function(e){if(!drag)return;var p=pt(e);drag.x=Math.min(p.x,start.x);drag.y=Math.min(p.y,start.y);drag.w=Math.abs(p.x-start.x);drag.h=Math.abs(p.y-start.y);ask()});
function end(){if(!drag)return;var min=Math.min(W(),H())*.01;if(drag.w>min&&drag.h>min)areas.push(drag);drag=null;ask()}
view.addEventListener('pointerup',end);view.addEventListener('pointercancel',function(){drag=null;ask()});
$('undo').addEventListener('click',function(){areas.pop();ask()});$('clear').addEventListener('click',function(){areas=[];ask()});
el.querySelectorAll('input:not([type=file]),select').forEach(function(i){i.addEventListener('input',ask)});
el.querySelector('input[type=file]').addEventListener('change',function(){var f=this.files[0];if(!f)return;var u=URL.createObjectURL(f),im=new Image();im.onload=function(){src=im;type=f.type;name=f.name.replace(/\.[^.]+$/,'');areas=[];fx=null;info.textContent=f.name+' · editing on your device. '+($('where').value==='all'?'':'Drag on the photo to mark an area.');draw()};im.onerror=function(){info.textContent='This browser cannot open that file. Try a JPG or PNG.'};im.src=u});
el.querySelector('.save').addEventListener('click',function(){var png=$('fmt').value==='png',out=compose();if(!png){var c=mk(out.width,out.height),x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(out,0,0);out=c}
out.toBlob(function(b){if(!b)return;var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name+(mode==='blur'?'-blurred.':'-pixelated.')+(png?'png':'jpg');document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000)},png?'image/png':'image/jpeg',.92)});
src=sample();areas=[{x:505,y:485,w:230,h:90,oval:false}];draw();
})(this);

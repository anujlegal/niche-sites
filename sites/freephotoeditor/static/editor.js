(function(){
var root=document.querySelector('[data-tool]');if(!root)return;
var tool=root.getAttribute('data-tool');
var file=root.querySelector('input[type=file]'),cv=root.querySelector('canvas'),ctx=cv.getContext('2d'),dl=root.querySelector('.dl'),info=root.querySelector('.info');
var img=new Image(),name='image',ready=false;
function $(n){return root.querySelector('[name='+n+']')}
function val(n){var e=$(n);return e?(e.type==='checkbox'?e.checked:e.value):null}
file.addEventListener('change',function(){var f=file.files[0];if(!f)return;name=f.name.replace(/\.[^.]+$/,'');var r=new FileReader();r.onload=function(){img.onload=function(){ready=true;init();render()};img.src=r.result};r.readAsDataURL(f)});
root.querySelectorAll('input:not([type=file]),select').forEach(function(e){e.addEventListener('input',function(){if(ready)render()})});
function init(){if(tool==='resize'){$('w').value=img.naturalWidth;$('h').value=img.naturalHeight}
 if(info)info.textContent='Original: '+img.naturalWidth+' × '+img.naturalHeight+' px';
 root.querySelector('.work').hidden=false}
if(tool==='resize'){var lastW=true;$('w').addEventListener('input',function(){lastW=true;if(val('lock'))$('h').value=Math.round(val('w')*img.naturalHeight/img.naturalWidth)});$('h').addEventListener('input',function(){if(val('lock'))$('w').value=Math.round(val('h')*img.naturalWidth/img.naturalHeight)})}
function render(){
 var W=img.naturalWidth,H=img.naturalHeight;
 if(tool==='resize'){var w=Math.max(1,parseInt(val('w'))||W),h=Math.max(1,parseInt(val('h'))||H);cv.width=w;cv.height=h;ctx.imageSmoothingQuality='high';ctx.drawImage(img,0,0,w,h)}
 else if(tool==='crop'){var r=val('ratio').split(':').map(Number),tr=r[0]/r[1],cw=W,ch=H;if(W/H>tr){cw=Math.round(H*tr)}else{ch=Math.round(W/tr)}var ox=(W-cw)*val('x')/100,oy=(H-ch)*val('y')/100;cv.width=cw;cv.height=ch;ctx.drawImage(img,ox,oy,cw,ch,0,0,cw,ch)}
 else if(tool==='rotate'){var a=parseInt(val('angle')),s=a%180!==0;cv.width=s?H:W;cv.height=s?W:H;ctx.save();ctx.translate(cv.width/2,cv.height/2);ctx.rotate(a*Math.PI/180);ctx.scale(val('fliph')?-1:1,val('flipv')?-1:1);ctx.drawImage(img,-W/2,-H/2);ctx.restore()}
 else if(tool==='filters'){cv.width=W;cv.height=H;ctx.filter='brightness('+val('b')+'%) contrast('+val('c')+'%) saturate('+val('s')+'%) grayscale('+val('g')+'%) sepia('+val('p')+'%) blur('+val('bl')+'px)';ctx.drawImage(img,0,0);ctx.filter='none'}
 else if(tool==='compress'){var mw=parseInt(val('maxw'))||W,sc=Math.min(1,mw/W);cv.width=Math.round(W*sc);cv.height=Math.round(H*sc);ctx.drawImage(img,0,0,cv.width,cv.height)}
 else if(tool==='frame'){var p=val('preset').split('x').map(Number),fw=p[0],fh=p[1];cv.width=fw;cv.height=fh;ctx.fillStyle=val('bg');ctx.fillRect(0,0,fw,fh);var k=val('fit')==='fill'?Math.max(fw/W,fh/H):Math.min(fw/W,fh/H),dw=W*k,dh=H*k;ctx.imageSmoothingQuality='high';ctx.drawImage(img,(fw-dw)/2,(fh-dh)/2,dw,dh)}
 output()}
function output(){var fmt=val('format')||'image/jpeg',q=(parseInt(val('q'))||92)/100;
 cv.toBlob(function(b){if(!b)return;var u=URL.createObjectURL(b);dl.href=u;var ext=fmt.split('/')[1].replace('jpeg','jpg');dl.download=name+'-edited.'+ext;
 if(info)info.textContent='Output: '+cv.width+' × '+cv.height+' px · '+(b.size/1024).toFixed(0)+' KB'+(file.files[0]?' (original '+(file.files[0].size/1024).toFixed(0)+' KB)':'')},fmt,q)}
})();

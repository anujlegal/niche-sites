(function(){var f=document.getElementById('wh');if(!f)return;
function go(){var g=[0,1,2,3,4].map(function(i){return (document.getElementById('g'+i).value||'').toLowerCase().replace(/[^a-z]/g,'')});
var y=(document.getElementById('y').value||'').toLowerCase().replace(/[^a-z]/g,''),x=(document.getElementById('x').value||'').toLowerCase().replace(/[^a-z]/g,'');
var bad=[0,1,2,3,4].map(function(i){return (document.getElementById('n'+i).value||'').toLowerCase().replace(/[^a-z]/g,'')});
var r=WORDS5.filter(function(w){for(var i=0;i<5;i++){if(g[i]&&w[i]!==g[i])return false;if(bad[i]&&bad[i].indexOf(w[i])>-1)return false}
for(var j=0;j<y.length;j++)if(w.indexOf(y[j])<0)return false;
for(var k=0;k<x.length;k++)if(w.indexOf(x[k])>-1&&g.indexOf(x[k])<0&&y.indexOf(x[k])<0)return false;return true});
document.getElementById('res').innerHTML='<b>'+r.length+' possible word'+(r.length===1?'':'s')+'</b>, most common first:<br><span class="mono" style="word-spacing:10px;line-height:2">'+r.slice(0,200).map(function(w){return w.toUpperCase()}).join(' ')+'</span>'}
f.querySelectorAll('input').forEach(function(i){i.addEventListener('input',go)});go()})();

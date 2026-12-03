(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const toast=m=>{let t=$('.toast');if(!t){t=document.createElement('div');t.className='toast';document.body.appendChild(t)}t.textContent=m;t.classList.add('on');clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove('on'),1600)};
const mb=$('.mb');if(mb)mb.onclick=()=>$('.nav').classList.toggle('on');
$$('[data-copy]').forEach(b=>b.onclick=()=>{const t=b.closest('li').querySelector('.tx').innerText;navigator.clipboard.writeText(t).then(()=>toast('Copied'),()=>toast('Press and hold to copy'))});
$$('[data-wa]').forEach(a=>{const t=a.closest('li').querySelector('.tx').innerText;a.href='https://wa.me/?text='+encodeURIComponent(t)});
$$('[data-card]').forEach(a=>{const t=a.closest('li').querySelector('.tx').innerText;a.href=a.dataset.card+'?m='+encodeURIComponent(t)});
// countdown
$$('.cd[data-t]').forEach(el=>{const T=new Date(el.dataset.t).getTime();const f=()=>{let d=Math.max(0,T-Date.now());const D=Math.floor(d/864e5),H=Math.floor(d%864e5/36e5),M=Math.floor(d%36e5/6e4),S=Math.floor(d%6e4/1e3);
el.querySelector('.n').innerHTML=[[D,'days'],[H,'hours'],[M,'mins'],[S,'secs']].map(([v,l])=>`<div>${String(v).padStart(2,'0')}<small>${l}</small></div>`).join('')};f();setInterval(f,1000)});
const G=$('#gd')?JSON.parse($('#gd').textContent):null;
const shuf=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
// trivia
const tv=$('#trivia');if(tv&&G){let qs=shuf(G.trivia).slice(0,10),i=0,sc=0;
const show=()=>{if(i>=qs.length){tv.innerHTML=`<p class="kick">Your score</p><div class="big">${sc} / ${qs.length}</div><p>${sc>=8?'Expert level. Take a bow.':sc>=5?'Solid. You clearly pay attention.':'Plenty to learn, which is half the fun.'}</p><button class="btn" id="again">Play another round</button>`;$('#again').onclick=()=>{qs=shuf(G.trivia).slice(0,10);i=0;sc=0;show()};return}
const q=qs[i];tv.innerHTML=`<p class="kick">Question ${i+1} of ${qs.length}</p><h3>${q.q}</h3><div class="opts">${q.options.map((o,k)=>`<button data-k="${k}">${o}</button>`).join('')}</div><p class="fact" hidden></p>`;
$$('.opts button',tv).forEach(b=>b.onclick=()=>{if(tv.dataset.lock)return;tv.dataset.lock=1;const k=+b.dataset.k;if(k===q.answer)sc++;b.classList.add(k===q.answer?'ok':'no');$$('.opts button',tv)[q.answer].classList.add('ok');const f=$('.fact',tv);f.hidden=false;f.textContent=q.fact||'';
const n=document.createElement('button');n.className='btn';n.textContent=i+1<qs.length?'Next question':'See score';n.onclick=()=>{delete tv.dataset.lock;i++;show()};tv.appendChild(n)})};show()}
// memory
const mm=$('#memory');if(mm&&G){const start=()=>{let cards=shuf([...G.memory,...G.memory]),open=[],moves=0,done=0;mm.innerHTML=`<p>Moves: <b id="mv">0</b></p><div class="grid4">${cards.map((c,k)=>`<div class="mc h" data-k="${k}">${c}</div>`).join('')}</div>`;
$$('.mc',mm).forEach(el=>el.onclick=()=>{if(!el.classList.contains('h')||open.length===2)return;el.classList.remove('h');open.push(el);if(open.length===2){moves++;$('#mv').textContent=moves;const[a,b]=open;if(a.textContent===b.textContent){a.classList.add('done');b.classList.add('done');open=[];done++;if(done===G.memory.length){const p=document.createElement('p');p.innerHTML=`<b>Solved in ${moves} moves.</b> <button class="btn">Play again</button>`;p.querySelector('button').onclick=start;mm.appendChild(p)}}else setTimeout(()=>{a.classList.add('h');b.classList.add('h');open=[]},750)}})};start()}
// scramble
const sb=$('#scramble');if(sb&&G){let ws=shuf(G.scramble),i=0,sc=0;const mix=w=>{let s;do{s=shuf(w.split('')).join('')}while(s===w&&w.length>1);return s};
const show=()=>{const w=ws[i%ws.length];sb.innerHTML=`<p class="kick">Word ${i+1} · Score ${sc}</p><div class="big" style="letter-spacing:.2em">${mix(w)}</div><div class="row"><input type="text" id="gs" placeholder="Your answer" autocomplete="off"><button class="btn" id="ck">Check</button><button class="btn o" id="sk">Reveal</button></div><p id="fb"></p>`;
const ck=()=>{const v=$('#gs').value.trim().toUpperCase();if(v===w){sc++;$('#fb').textContent='Correct!';i++;setTimeout(show,700)}else $('#fb').textContent='Not quite, try again.'};$('#ck').onclick=ck;$('#gs').onkeydown=e=>{if(e.key==='Enter')ck()};$('#sk').onclick=()=>{$('#fb').textContent='It was '+w;i++;setTimeout(show,1200)};$('#gs').focus()};show()}
// card maker
const cm=$('#cardmaker');if(cm&&G){const cv=$('canvas',cm),x=cv.getContext('2d');const q=new URLSearchParams(location.search).get('m');if(q)$('#cmsg').value=q;else $('#cmsg').value=G.wishes[Math.floor(Math.random()*G.wishes.length)];
const wrap=(t,w)=>{const out=[];t.split('\n').forEach(par=>{let line='';par.split(' ').forEach(word=>{const tt=line?line+' '+word:word;if(x.measureText(tt).width>w&&line){out.push(line);line=word}else line=tt});out.push(line)});return out};
const draw=()=>{const th=$('#cth').value.split('|');x.fillStyle=th[0];x.fillRect(0,0,1080,1080);x.strokeStyle=th[1];x.lineWidth=6;x.strokeRect(50,50,980,980);x.fillStyle=th[1];x.textAlign='center';x.font=`64px ${G.font}`;x.fillText(G.title,540,190);x.font='34px Inter, sans-serif';
x.fillStyle=th[2];const ls=wrap($('#cmsg').value,820);let y=540-ls.length*24;ls.slice(0,14).forEach(l=>{x.fillText(l,540,y);y+=50});const fr=$('#cfrom').value.trim();if(fr){x.font=`italic 40px ${G.font}`;x.fillStyle=th[1];x.fillText('With love, '+fr,540,900)}x.font='22px Inter, sans-serif';x.fillStyle=th[2];x.globalAlpha=.6;x.fillText(G.domain,540,990);x.globalAlpha=1};
$$('input,textarea,select',cm).forEach(e=>e.oninput=draw);$('#cdl').onclick=()=>{const a=document.createElement('a');a.download='card.png';a.href=cv.toDataURL('image/png');a.click()};$('#cnew').onclick=()=>{$('#cmsg').value=G.wishes[Math.floor(Math.random()*G.wishes.length)];draw()};document.fonts?document.fonts.ready.then(draw):draw()}
// secret santa
const ss=$('#santa');if(ss){$('#ssgo').onclick=()=>{const ns=[...new Set($('#ssn').value.split(/\n|,/).map(s=>s.trim()).filter(Boolean))];if(ns.length<3){toast('Add at least 3 names');return}let r;do{r=shuf(ns)}while(r.some((v,k)=>v===ns[k]));
$('#ssr').innerHTML=`<p>Pass the screen around. Each person taps their own name to see who they are buying for.</p>`+ns.map((n,k)=>`<div class="pair"><b>${n}</b><button class="btn o" data-r="${r[k]}">Reveal my match</button></div>`).join('');$$('#ssr [data-r]').forEach(b=>b.onclick=()=>{if(b.dataset.s){b.textContent='Reveal my match';delete b.dataset.s}else{b.textContent='You have: '+b.dataset.r+' (tap to hide)';b.dataset.s=1}})}}
// resolution generator
const rg=$('#resgen');if(rg&&G){const sel=$('#rcat');const all=G.res;sel.innerHTML='<option value="">Any category</option>'+Object.keys(all).map(k=>`<option>${k}</option>`).join('');const go=()=>{const pool=sel.value?all[sel.value]:Object.values(all).flat();$('#rout').textContent=pool[Math.floor(Math.random()*pool.length)]};$('#rgo').onclick=go;go()}
// potluck
const pl=$('#potluck');if(pl){const cats=['Main','Side','Salad','Bread','Dessert','Drinks','Appetizer','Supplies'];$('#pcat').innerHTML=cats.map(c=>`<option>${c}</option>`).join('');let items=[];try{items=JSON.parse(localStorage.getItem('potluck')||'[]')}catch(e){}
const render=()=>{try{localStorage.setItem('potluck',JSON.stringify(items))}catch(e){}$('#plist').innerHTML=cats.filter(c=>items.some(i=>i.c===c)).map(c=>`<h3 style="margin-top:18px">${c}</h3>`+items.map((i,k)=>i.c===c?`<div class="pair"><span><b>${i.d}</b>${i.n?' · '+i.n:''}</span><button class="btn o" data-x="${k}">Remove</button></div>`:'').join('')).join('')||'<p>No dishes yet. Add the first one above.</p>';$$('#plist [data-x]').forEach(b=>b.onclick=()=>{items.splice(+b.dataset.x,1);render()})};
$('#padd').onclick=()=>{const d=$('#pdish').value.trim();if(!d)return;items.push({c:$('#pcat').value,d,n:$('#pname').value.trim()});$('#pdish').value='';$('#pname').value='';render()};
$('#pcopy').onclick=()=>{const t='Potluck plan\n'+cats.filter(c=>items.some(i=>i.c===c)).map(c=>c+':\n'+items.filter(i=>i.c===c).map(i=>'- '+i.d+(i.n?' ('+i.n+')':'')).join('\n')).join('\n');navigator.clipboard.writeText(t).then(()=>toast('List copied'))};$('#pclear').onclick=()=>{items=[];render()};render()}
})();

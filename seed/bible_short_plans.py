# Generates short Bible reading plan tables from chapter counts in the public-domain KJV JSON
# (github.com/thiagobodruk/bible, en_kjv.json). Verse quotes are pulled from the same file, not typed.
import json,re,sys
B=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/kjv.json',encoding='utf-8-sig'))
NAMES=[b['name'] for b in B]
def clean(s): return re.sub(r'\s+',' ',re.sub(r'[{}]','',s)).strip()
def verse(book,ch,v): return clean(B[NAMES.index(book)]['chapters'][ch-1][v-1])
def words(book,ch): return sum(len(clean(x).split()) for x in B[NAMES.index(book)]['chapters'][ch-1])
def chapters(books): return [(bk,c) for bk in books for c in range(1,len(B[NAMES.index(bk)]['chapters'])+1)]
def label(chs):
    out=[];i=0
    while i<len(chs):
        bk=chs[i][0]; j=i
        while j+1<len(chs) and chs[j+1][0]==bk: j+=1
        a,b=chs[i][1],chs[j][1]
        one=len(B[NAMES.index(bk)]['chapters'])==1
        out.append(bk if one else (f"{bk} {a}" if a==b else f"{bk} {a}–{b}")); i=j+1
    return "; ".join(out)
def split(chs,days):
    n=len(chs); return [chs[d*n//days:(d+1)*n//days] for d in range(days)]
def table(rows,head=("Day","Read","Minutes")):
    t='<table class="left plan"><tr><th></th>'+"".join(f"<th>{h}</th>" for h in head)+'</tr>\n'
    for i,(r,mins) in enumerate(rows,1):
        t+=f'<tr><td><input type="checkbox" aria-label="Day {i} done"></td><td>Day {i}</td><td>{r}</td><td>{mins}</td></tr>\n'
    return t+'</table>'
def mins(chs): return max(1,round(sum(words(b,c) for b,c in chs)/200))
NT=NAMES[39:]; G=NAMES[39:43]
plans={}
nt=split(chapters(NT),90); plans['nt']=[(label(d),mins(d)) for d in nt]
gs=split(chapters(G),30); plans['gospels']=[(label(d),mins(d)) for d in gs]
pp=[]
for d in range(1,32):
    chs=([('Psalms',c) for c in range(d*5-4,d*5+1)] if d<=30 else [])+[('Proverbs',d)]
    pp.append((label(chs),mins(chs)))
plans['pp']=pp
if __name__=='__main__':
    for k,v in plans.items(): print(k,len(v),v[:2],v[-1],'total min',sum(m for _,m in v))
    print('NT ch',len(chapters(NT)),'G ch',len(chapters(G)))
    print(verse('Psalms',119,105)); print(verse('Proverbs',3,5),verse('Proverbs',3,6)); print(verse('John',20,31)); print(verse('2 Timothy',3,16)); print(verse('Psalms',1,1)); print(verse('Matthew',4,4))
    print([ (i+1,r,m) for i,(r,m) in enumerate(pp) if m>20])

def render(path):
    """Replace {{TABLE:key}} and {{V:Book|ch|v}} placeholders in a content file."""
    s=open(path).read()
    s=re.sub(r'\{\{TABLE:(\w+)\}\}',lambda m: table(plans[m.group(1)]),s)
    s=re.sub(r'\{\{V:([^|]+)\|(\d+)\|(\d+)\}\}',lambda m: verse(m.group(1),int(m.group(2)),int(m.group(3))),s)
    open(path,'w').write(s)

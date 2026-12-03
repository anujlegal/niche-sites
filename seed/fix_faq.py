import re,glob,json,yaml
def split(f):
    s=open(f).read(); _,fm,body=s.split('---',2); return yaml.safe_load(fm),body
def dump(f,fm,body):
    open(f,'w').write('---\n'+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=1000)+'---'+body)
# word lists
for f in glob.glob('sites/dailyanswers/content/5-letter-words-starting-with-*.md'):
    fm,body=split(f)
    if fm.get('faq'): continue
    L=f[-4].upper()
    words=re.search(r'<p class="mono"[^>]*>(.*?)</p>',body).group(1).split()
    n=len(words)
    endE=[w for w in words if w.endswith('E')]; endY=[w for w in words if w.endswith('Y')]
    uniq=[w for w in words if len(set(w))==5]
    vow=[w for w in words if sum(c in 'AEIOU' for c in w)>=3]
    faq=[{'q':f'How many 5-letter words start with {L}?','a':f'This page lists {n} common five-letter words starting with {L}. Full Scrabble dictionaries include more, but most are rare words that Wordle does not use as answers.'},
         {'q':f'What are the most common 5-letter words starting with {L}?','a':f"The most common are {', '.join(words[:6])}."}]
    if endE: faq.append({'q':f'What 5-letter words start with {L} and end with E?','a':f"From this list: {', '.join(endE[:10])}."})
    if endY: faq.append({'q':f'What 5-letter words start with {L} and end with Y?','a':f"From this list: {', '.join(endY[:10])}."})
    if uniq: faq.append({'q':f'Which {L} words are good Wordle guesses?','a':f"Words with five different letters test the most letters at once. From this list: {', '.join(uniq[:8])}."})
    fm['faq']=faq
    fm['image']='/images/5-letter-words.webp'; fm['imageAlt']=f'Letter tiles spelling five-letter words, word list for words starting with {L}'; fm['imageW']=1200; fm['imageH']=675
    fm['updated']='2026-12-03'
    groups=''
    for title,arr in [(f'Ending in E',endE),(f'Ending in Y',endY),(f'With five different letters',uniq),('With three or more vowels',vow)]:
        if arr: groups+=f"\n### {title}\n\n{', '.join(arr)}\n"
    body=body.replace('\n Narrow it down',f"\n## {L} words by pattern\n{groups}\n Narrow it down",1)
    dump(f,fm,body)
# bible months
for f in glob.glob('sites/biblereadingplan/content/*-bible-reading-plan.md'):
    fm,body=split(f)
    if fm.get('faq') or 'in-a-year' in f: continue
    m=f.split('/')[-1].split('-')[0].capitalize()
    rows=re.findall(r'<td>(Day \d+)</td><td>([^<]+)</td></tr>',body)
    if not rows: continue
    fm['faq']=[
      {'q':f'What do I read in {m}?','a':f'{m} runs from {rows[0][0]} ({rows[0][1]}) to {rows[-1][0]} ({rows[-1][1]}) of the one-year plan. Each day lists the chapters to read.'},
      {'q':'How long does each day take?','a':'Most days are three or four chapters, about 15 to 20 minutes of reading.'},
      {'q':'What if I fall behind?','a':'Skip ahead to today\'s reading and catch up on missed days at the weekend, a little at a time. Trying to read several days at once is the usual reason people give up.'},
      {'q':f'Can I print the {m} plan?','a':'Yes. Use your browser\'s print option (Ctrl+P or Cmd+P) and the checklist prints as a table you can tick by hand.'}]
    fm['updated']='2026-12-03'
    dump(f,fm,body)
# calculators
calc={'tip-calculator':[
 {'q':'How much should I tip at a restaurant in the US?','a':'15% to 20% of the pre-tax bill is the usual range for table service, with 20% common for good service.'},
 {'q':'Should I tip on the total before or after tax?','a':'Etiquette guides usually say before tax, but tipping on the total is common and only adds a little.'},
 {'q':'How do I split a bill with a tip?','a':'Add the tip to the bill, then divide the total by the number of people. The calculator above does both steps.'}],
 'age-calculator':[
 {'q':'How is age calculated?','a':'Count the full years since your birth date, then the months and days left over. If your birthday has not come yet this year, you are one year younger than the year difference.'},
 {'q':'How old am I if I was born on February 29?','a':'In non-leap years most people count the birthday on February 28 or March 1. Legal rules differ by country.'},
 {'q':'Can I find my age in days?','a':'Yes. Enter your birth date and the calculator shows your age in years, months and days, plus the total number of days.'}],
 'hourly-to-salary-calculator':[
 {'q':'How do I convert an hourly wage to a yearly salary?','a':'Multiply the hourly rate by hours per week and then by 52. At $25 an hour and 40 hours a week, that is $25 × 40 × 52 = $52,000 a year before tax.'},
 {'q':'How many working hours are in a year?','a':'A full-time 40-hour week over 52 weeks is 2,080 hours. Take off unpaid holidays or leave if you have them.'},
 {'q':'How do I convert a salary to an hourly rate?','a':'Divide the yearly salary by 2,080 for a 40-hour week. $60,000 a year is about $28.85 an hour.'}]}
for k,v in calc.items():
    f=f'sites/everycalculator/content/{k}.md'; fm,body=split(f)
    if not fm.get('faq'): fm['faq']=v; dump(f,fm,body)
print('ok')

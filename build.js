// Static site builder for the niche sites.
// Usage: node build.js <slug>   (or "all")
// Reads sites/<slug>/site.json and sites/<slug>/content/*.md, writes dist/<slug>/.
const fs = require('fs');
const path = require('path');
const matter = require('gray-matter');
const { marked } = require('marked');

marked.setOptions({ gfm: true });

const esc = (s = '') => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const slugify = (s) => String(s).toLowerCase().replace(/&/g, 'and').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const fmtDate = (d) => new Date(d).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });
const iso = (d) => new Date(d).toISOString().slice(0, 10);

function write(file, data) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, data);
}

function copyDir(src, dst) {
  if (!fs.existsSync(src)) return;
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, e.name), d = path.join(dst, e.name);
    if (e.isDirectory()) copyDir(s, d); else { fs.mkdirSync(dst, { recursive: true }); fs.copyFileSync(s, d); }
  }
}

function css(site) {
  const t = site.theme || {};
  const serifRe = /Serif|Garamond|Lora|Newsreader/;
  const head = `${t.head || 'Inter'},${serifRe.test(t.head || '') ? 'Georgia,serif' : 'Arial,sans-serif'}`;
  const body = `${t.body || 'Inter'},${serifRe.test(t.body || '') ? 'Georgia,serif' : 'Arial,sans-serif'}`;
  const mono = t.mono ? `${t.mono},ui-monospace,monospace` : 'ui-monospace,SFMono-Regular,Menlo,monospace';
  const hw = serifRe.test(t.head || '') ? 600 : 700;
  return `:root{--a:${t.accent};--ink:${t.ink};--text:${t.text};--muted:${t.muted};--line:${t.line};--bg:${t.bg};--paper:${t.paper};--band:${t.ink};--head:${head};--body:${body};--mono:${mono}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:400 17.5px/1.7 var(--body);color:var(--text);background:var(--bg);text-rendering:optimizeLegibility}
a{color:var(--a);text-underline-offset:3px;text-decoration-thickness:1px}
img{max-width:100%;height:auto;display:block}
.wrap{max-width:1240px;margin:0 auto;padding:0 24px}
.narrow{max-width:760px}
header.site{background:var(--paper);border-bottom:1px solid var(--line)}
.top{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:18px 0 6px;flex-wrap:wrap}
.logo{font:${hw} 30px/1 var(--head);color:var(--ink);text-decoration:none;letter-spacing:${t.upper ? '.02em' : '-.02em'};${t.upper ? 'text-transform:uppercase;' : ''}}
.logo span{color:var(--a)}
.pill{background:var(--a);color:#fff;text-decoration:none;font:600 14px/1 var(--body);padding:0 20px;height:42px;display:inline-flex;align-items:center;border-radius:999px}
.pill:hover{background:var(--ink);color:#fff}
nav.main{display:flex;gap:26px;flex-wrap:wrap;overflow-x:auto}
nav.main a{color:var(--ink);text-decoration:none;font:700 13px/1 var(--body);letter-spacing:.08em;text-transform:uppercase;padding:14px 0 16px;border-bottom:3px solid transparent;white-space:nowrap}
nav.main a:hover{border-color:var(--a)}
nav.brands{display:flex;gap:8px;overflow-x:auto;padding:0 0 14px;scrollbar-width:thin;align-items:center}
nav.brands b{font:700 11px/1 var(--body);letter-spacing:.1em;text-transform:uppercase;color:var(--muted);white-space:nowrap;margin-right:4px}
nav.brands a{white-space:nowrap;text-decoration:none;color:var(--ink);font:600 13px/1 var(--body);padding:8px 12px;border:1px solid var(--line);border-radius:999px;background:var(--paper)}
nav.brands a:hover{border-color:var(--a);color:var(--a)}
ul.azlist{list-style:none;padding:0;margin:0 0 28px;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px}ul.azlist a{display:flex;flex-direction:column;gap:4px;padding:14px 16px;border:1px solid var(--line);border-radius:10px;background:var(--paper);text-decoration:none;color:var(--ink)}ul.azlist span{font-size:13px;color:var(--muted)}ul.azlist a:hover{border-color:var(--a)}
nav.brands a.all{background:var(--ink);color:#fff;border-color:var(--ink)}
main{padding:32px 0 0}
h1,h2,h3{font-family:var(--head);color:var(--ink);font-weight:${hw};letter-spacing:${t.upper ? '0' : '-.015em'};line-height:1.15}
h1{font-size:clamp(30px,4.2vw,46px);margin:6px 0 14px}
h2{font-size:clamp(23px,2.6vw,29px);margin:44px 0 12px}
h3{font-size:20px;margin:28px 0 8px}
p{margin:0 0 16px}
.kicker,.crumbs{font:700 12px/1.4 var(--body);letter-spacing:.11em;text-transform:uppercase;color:var(--a)}
.crumbs{color:var(--muted)}.crumbs a{color:var(--muted);text-decoration:none}.crumbs a:hover{color:var(--a)}
.meta{font-size:14px;color:var(--muted);margin:0 0 22px}
.lede{font-size:19px;line-height:1.55;color:var(--text);max-width:700px}
.answer{background:var(--paper);border:1px solid var(--line);border-top:3px solid var(--a);padding:18px 22px;margin:8px 0 30px}
.answer .kicker{display:block;margin-bottom:6px}
.answer p{margin:0;font-size:18px;color:var(--ink)}
.post{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;align-items:start}
article{max-width:740px;min-width:0}
figure.lead{margin:0 0 28px}figure.lead img{width:100%;aspect-ratio:16/9;object-fit:cover}
figcaption{font-size:13px;color:var(--muted);margin-top:8px}
article ul,article ol{padding-left:22px}article li{margin:6px 0}
article table{border-collapse:collapse;width:100%;margin:18px 0 26px;font-size:16px;background:var(--paper)}
.tablewrap{overflow-x:auto}
article th{font-size:12.5px;letter-spacing:.08em;text-transform:uppercase;color:#fff;background:var(--ink);font-weight:700;text-align:left;padding:11px 12px}
article td{border-bottom:1px solid var(--line);padding:11px 12px;vertical-align:top;color:var(--ink)}
article td:last-child,article th:last-child{text-align:right}
article table.left td:last-child,article table.left th:last-child{text-align:left}
aside.rail{position:sticky;top:20px;display:flex;flex-direction:column;gap:18px}
aside.rail .h{font:700 12px/1 var(--body);letter-spacing:.11em;text-transform:uppercase;color:var(--muted);border-bottom:2px solid var(--ink);padding-bottom:10px}
.mini{display:grid;grid-template-columns:96px 1fr;gap:12px;text-decoration:none;color:var(--ink);align-items:center}
.mini img{width:96px;height:72px;object-fit:cover}
.mini span{font:${hw} 16px/1.3 var(--head)}
.mini:hover span{color:var(--a)}
.faq{margin-top:40px}
.faq details{border-top:1px solid var(--line);padding:14px 0}
.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{font:${hw} 18px/1.4 var(--head);color:var(--ink);cursor:pointer;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:'+';float:right;color:var(--a);font-weight:400}
.faq details[open] summary::after{content:'−'}
.faq details p{margin:10px 0 0}
.shead{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid var(--ink);padding-bottom:10px;margin:52px 0 24px}
.shead h2{margin:0;font-size:clamp(23px,2.4vw,30px)}.shead a{font-size:14px;font-weight:700;text-decoration:none}
.hero{display:grid;grid-template-columns:minmax(0,2fr) minmax(280px,1fr);gap:32px}
.feature{position:relative;display:block;text-decoration:none;color:var(--ink)}
.feature img{width:100%;height:540px;object-fit:cover}
.feature .card{position:absolute;left:24px;right:24px;bottom:24px;max-width:540px;background:var(--paper);padding:22px 26px}
.feature .t{display:block;font:${hw} clamp(24px,2.6vw,34px)/1.15 var(--head);margin:8px 0}
.feature .d{display:block;font-size:15.5px;line-height:1.5;color:var(--muted)}
.feature:hover .t{color:var(--a)}
.side{display:flex;flex-direction:column;gap:20px}
.side .h{font:700 12px/1 var(--body);letter-spacing:.11em;text-transform:uppercase;color:var(--muted);border-bottom:2px solid var(--ink);padding-bottom:10px}
.side a{display:grid;grid-template-columns:132px 1fr;gap:16px;align-items:center;text-decoration:none;color:var(--ink)}
.side img{width:132px;height:92px;object-fit:cover}
.side .t{display:block;font:${hw} 18px/1.3 var(--head);margin-top:4px}
.side a:hover .t{color:var(--a)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:30px 28px}
.grid a{display:flex;flex-direction:column;gap:10px;text-decoration:none;color:var(--ink)}
.grid img{width:100%;aspect-ratio:4/3;object-fit:cover}
.grid .t{font:${hw} 20px/1.3 var(--head)}
.grid .d{font-size:15px;line-height:1.5;color:var(--muted)}
.grid a:hover .t{color:var(--a)}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:16px}
.tiles a{background:var(--paper);border:1px solid var(--line);padding:20px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:6px}
.tiles a:hover{border-color:var(--a)}
.tiles .t{font:${hw} 18px/1.3 var(--head)}.tiles .d{font-size:14.5px;line-height:1.5;color:var(--muted)}
.letters{display:grid;grid-template-columns:repeat(auto-fill,minmax(52px,1fr));gap:8px}
.letters a{height:52px;display:flex;align-items:center;justify-content:center;background:var(--paper);border:1px solid var(--line);text-decoration:none;color:var(--ink);font:500 19px/1 var(--mono)}
.letters a:hover{border-color:var(--a);color:var(--a)}
.toolhero{padding:8px 0 4px}.toolhero h1{max-width:820px}
.module{background:var(--paper);border:1px solid var(--line)}
.band{background:var(--band);color:#fff;margin-top:64px}
.band .wrap{display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between;padding-top:44px;padding-bottom:44px}
.band h2{color:#fff;margin:0 0 6px;font-size:28px}.band p{margin:0;opacity:.85;max-width:560px}
.band form{display:flex;gap:10px;flex-wrap:wrap}
.band input[type=email]{height:46px;width:290px;max-width:100%;border:0;padding:0 14px;font:inherit;font-size:16px}
.band button{height:46px;background:var(--a);color:#fff}
button,.btn{background:var(--ink);color:var(--paper);border:0;border-radius:2px;padding:12px 20px;font:600 15px/1 var(--body);cursor:pointer;text-decoration:none;display:inline-block}
button:hover,.btn:hover{background:var(--a);color:#fff}
.copy{border-bottom:1px solid var(--line);padding:18px 0;display:grid;grid-template-columns:1fr auto;gap:18px;align-items:start}
.copy p{margin:0;font:400 19px/1.55 var(--head);color:var(--ink)}
.copy button{background:transparent;color:var(--a);border:1px solid var(--line);padding:8px 12px;font-size:13px}
.copy button:hover{border-color:var(--a);background:transparent;color:var(--a)}
.tool{background:var(--paper);border:1px solid var(--line);padding:26px;margin:8px 0 32px}
.tool label{display:block;font-size:13px;letter-spacing:.06em;text-transform:uppercase;font-weight:700;color:var(--muted);margin:14px 0 6px}
.tool input,.tool select,.tool textarea{width:100%;padding:11px 12px;border:1px solid var(--line);border-radius:2px;font:inherit;font-size:16px;background:var(--bg);color:var(--ink)}
.tool input:focus,.tool select:focus{outline:2px solid var(--a);outline-offset:-1px}
.tool .row{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:0 16px}
.result{border-top:2px solid var(--a);margin-top:22px;padding-top:14px;color:var(--ink)}
.result .big{font:600 34px/1.1 var(--mono);color:var(--ink);display:block;margin:4px 0}
.mono{font-family:var(--mono)}
.credit{font-size:13px;color:var(--muted);margin-top:6px}
.sources{font-size:15px;margin-top:36px}.sources h2{font-size:18px}
.note{font-size:14px;color:var(--muted);border-top:1px solid var(--line);padding-top:12px;margin-top:28px}
footer.site{background:var(--paper);border-top:1px solid var(--line);padding:30px 0 40px;font-size:14px;color:var(--muted)}
.band+footer.site{border-top:0}
footer.site .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer.site a{color:var(--muted);text-decoration:none;margin-right:18px}footer.site a:hover{color:var(--a)}
footer.site p{margin:0 0 6px}
@media print{header.site,footer.site,.band,.note,button,.sources,aside.rail{display:none!important}body{background:#fff;font-size:12pt}main{padding:0}.post{display:block}article{max-width:none}}
@media(max-width:900px){.hero,.post{grid-template-columns:1fr}.feature img{height:380px}.feature .card{position:static;max-width:none}aside.rail{position:static}}
@media(max-width:600px){body{font-size:17px}.side a{grid-template-columns:104px 1fr}.side img{width:104px;height:78px}nav.main{gap:18px;flex-wrap:nowrap}.logo{font-size:25px}}
`;
}

function jsonld(obj) {
  return `<script type="application/ld+json">${JSON.stringify(obj).replace(/</g, '\\u003c')}</script>`;
}

function layout(site, { title, description, canonical, body, schema = [], type = 'website', image, preload }) {
  const fullTitle = title === site.name ? `${site.name}: ${site.tagline}` : `${title} | ${site.name}`;
  const robots = site.indexable ? 'index,follow,max-image-preview:large' : 'noindex,nofollow';
  const nav = (site.nav || []).map((n) => `<a href="${n.href}">${esc(n.label)}</a>`).join('');
  const abs = image ? (image.startsWith('http') ? image : site.baseUrl + image) : '';
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(fullTitle)}</title>
<meta name="description" content="${esc(description)}">
<link rel="canonical" href="${canonical}">
<meta name="robots" content="${robots}">
<meta property="og:type" content="${type}"><meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(description)}"><meta property="og:url" content="${canonical}"><meta property="og:site_name" content="${esc(site.name)}">
${abs ? `<meta property="og:image" content="${abs}"><meta name="twitter:image" content="${abs}">` : ''}<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="${esc(site.name)}" href="${site.baseUrl}/rss.xml">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
${preload ? `<link rel="preload" as="image" href="${preload}">` : ''}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?${site.theme.fonts}&display=swap">
<style>${css(site)}</style>
${schema.map(jsonld).join('\n')}
</head><body>
<header class="site"><div class="wrap"><div class="top"><a class="logo" href="/">${esc(site.logoA || site.name)}<span>${esc(site.logoB || '')}</span></a>${site.signup ? `<a class="pill" href="#newsletter">${esc(site.signup.cta || 'Newsletter')}</a>` : ''}</div><nav class="main" aria-label="Main">${nav}</nav>${site._brands && site._brands.length ? `<nav class="brands" aria-label="Restaurants"><b>Menus</b>${site._brands.map((b) => `<a href="${b.href}">${esc(b.label)}</a>`).join('')}<a class="all" href="/restaurants/">All A–Z</a></nav>` : ''}</div></header>
<main><div class="wrap">${body}</div></main>
${signupBlock(site)}
<footer class="site"><div class="wrap"><div><p><strong style="color:var(--ink)">${esc(site.name)}</strong></p><p>${esc(site.footerNote || site.tagline)}</p></div><div><p><a href="/about/">About</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/disclaimer/">Disclaimer</a></p><p>&copy; ${new Date().getUTCFullYear()} ${esc(site.name)}</p></div></div></footer>
</body></html>`;
}

function signupBlock(site) {
  if (!site.signup) return '';
  return `<section class="band" id="newsletter"><div class="wrap"><div><h2>${esc(site.signup.title)}</h2><p>${esc(site.signup.text)}</p></div>
<form name="newsletter" method="POST" data-netlify="true" netlify-honeypot="company" action="/thanks/">
<input type="hidden" name="form-name" value="newsletter"><p hidden><label>Leave empty <input name="company"></label></p>
<input type="email" name="email" placeholder="Your email address" required aria-label="Email address"><button type="submit">${esc(site.signup.button || 'Subscribe')}</button></form></div></section>`;
}

const pic = (p, cls = '', eager = false) => p.image ? `<img src="${p.image}" alt="${esc(p.imageAlt || p.title)}" width="${p.imageW || 1200}" height="${p.imageH || 675}" ${eager ? 'fetchpriority="high"' : 'loading="lazy" decoding="async"'}${cls ? ` class="${cls}"` : ''}>` : '';
const kick = (p) => p.category ? `<span class="kicker">${esc(p.category)}</span>` : '';
const gridCard = (p) => `<a href="/${p.slug}/">${pic(p)}${kick(p)}<span class="t">${esc(p.listTitle || p.title)}</span><span class="d">${esc(p.description)}</span></a>`;
const tileCard = (p) => `<a href="/${p.slug}/">${kick(p)}<span class="t">${esc(p.listTitle || p.title)}</span><span class="d">${esc(p.description)}</span></a>`;
const cards = (arr) => {
  const withImg = arr.every((p) => p.image);
  return withImg ? `<div class="grid">${arr.map(gridCard).join('')}</div>` : `<div class="tiles">${arr.map(tileCard).join('')}</div>`;
};
const list = (arr) => cards(arr);

function loadPosts(dir) {
  const cdir = path.join(dir, 'content');
  if (!fs.existsSync(cdir)) return [];
  return fs.readdirSync(cdir).filter((f) => f.endsWith('.md')).map((f) => {
    const raw = fs.readFileSync(path.join(cdir, f), 'utf8');
    const { data, content } = matter(raw);
    const slug = data.slug || f.replace(/\.md$/, '');
    if (data.draft) return null;
    return { ...data, slug, html: marked.parse(content), date: data.date || '2026-12-01', updated: data.updated || data.date || '2026-12-01' };
  }).filter(Boolean).sort((a, b) => (a.order ?? 999) - (b.order ?? 999) || new Date(b.date) - new Date(a.date));
}

function postSchema(site, p, url) {
  const out = [];
  const author = { '@type': 'Organization', name: site.name, url: site.baseUrl };
  if (p.type === 'recipe' && p.recipe) {
    const r = p.recipe;
    out.push({ '@context': 'https://schema.org', '@type': 'Recipe', name: p.title, description: p.description, datePublished: iso(p.date), author,
      recipeYield: r.yield, prepTime: r.prepTime, cookTime: r.cookTime, totalTime: r.totalTime, recipeCategory: r.category, recipeCuisine: r.cuisine,
      recipeIngredient: r.ingredients, recipeInstructions: (r.steps || []).map((s) => ({ '@type': 'HowToStep', text: s })),
      nutrition: r.calories ? { '@type': 'NutritionInformation', calories: r.calories } : undefined, image: p.image ? [site.baseUrl + p.image] : undefined });
  } else if (p.type === 'tool') {
    out.push({ '@context': 'https://schema.org', '@type': 'WebApplication', name: p.title, description: p.description, url, applicationCategory: p.appCategory || 'UtilitiesApplication', operatingSystem: 'Any', offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' } });
  } else {
    out.push({ '@context': 'https://schema.org', '@type': p.schemaType || 'Article', headline: p.title, description: p.description, datePublished: iso(p.date), dateModified: iso(p.updated), author, publisher: author, mainEntityOfPage: url, image: p.image ? [site.baseUrl + p.image] : undefined });
  }
  if (p.howto) {
    out.push({ '@context': 'https://schema.org', '@type': 'HowTo', name: p.title, step: p.howto.map((s, i) => ({ '@type': 'HowToStep', position: i + 1, text: s })) });
  }
  if (p.faq && p.faq.length) {
    out.push({ '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: p.faq.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })) });
  }
  const crumbs = [{ name: 'Home', item: site.baseUrl + '/' }];
  if (p.category) crumbs.push({ name: p.category, item: `${site.baseUrl}/category/${slugify(p.category)}/` });
  crumbs.push({ name: p.title, item: url });
  out.push({ '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: crumbs.map((c, i) => ({ '@type': 'ListItem', position: i + 1, ...c })) });
  return out;
}

function buildSite(slug) {
  const dir = path.join(__dirname, 'sites', slug);
  const site = JSON.parse(fs.readFileSync(path.join(dir, 'site.json'), 'utf8'));
  site.baseUrl = (process.env.BASE_URL_OVERRIDE || site.baseUrl).replace(/\/$/, '');
  const out = path.join(__dirname, 'dist', slug);
  fs.rmSync(out, { recursive: true, force: true });
  const posts = loadPosts(dir);
  const pages = []; // for sitemap
  if (site.brandNav) {
    const order = site.brandNav;
    const bp = posts.filter((p) => p.listTitle && /chains|donuts/i.test(p.category || ''));
    bp.sort((a, b) => { const ia = order.indexOf(a.slug), ib = order.indexOf(b.slug); return (ia < 0 ? 999 : ia) - (ib < 0 ? 999 : ib) || a.listTitle.localeCompare(b.listTitle); });
    site._brands = bp.map((p) => ({ label: p.listTitle, href: `/${p.slug}/` }));
    site._brandPosts = bp;
  }

  // posts
  for (const p of posts) {
    const url = `${site.baseUrl}/${p.slug}/`;
    const related = posts.filter((x) => x.slug !== p.slug && x.category === p.category).slice(0, 4);
    const others = posts.filter((x) => x.slug !== p.slug);
    const railItems = [...others.filter((x) => x.category === p.category), ...others.filter((x) => x.category !== p.category)].slice(0, 5);
    const rail = railItems.length ? `<aside class="rail"><span class="h">${esc(site.railTitle || 'Read next')}</span>${railItems.map((x) => `<a class="mini" href="/${x.slug}/">${x.image ? pic(x) : ''}<span>${esc(x.listTitle || x.title)}</span></a>`).join('')}</aside>` : '';
    const ans = p.answer ? `<div class="answer"><span class="kicker">${esc(site.answerLabel || 'In short')}</span><p>${esc(p.answer)}</p></div>` : '';
    const html = p.html.replace(/<table/g, '<div class="tablewrap"><table').replace(/<\/table>/g, '</table></div>');
    const body = `<div class="post"><article><p class="crumbs"><a href="/">Home</a>${p.category ? ` / <a href="/category/${slugify(p.category)}/">${esc(p.category)}</a>` : ''}</p>
<h1>${esc(p.title)}</h1>
<p class="meta">Updated ${fmtDate(p.updated)}${p.author ? ` · By ${esc(p.author)}` : ''}</p>
${p.type !== 'tool' ? ans : ''}
${p.image && p.type !== 'tool' ? `<figure class="lead">${pic(p, '', true)}<figcaption>${esc((p.imageCaption || p.imageAlt || '').replace(/([^.!?])$/, '$1.'))}${site.imageNote ? ` ${esc(site.imageNote)}` : ''}</figcaption></figure>` : ''}
${html}
${p.type === 'tool' ? ans : ''}
${p.faq && p.faq.length ? `<section class="faq"><h2>Frequently asked questions</h2>${p.faq.map((f) => `<details open><summary>${esc(f.q)}</summary><p>${esc(f.a)}</p></details>`).join('')}</section>` : ''}
${p.sources && p.sources.length ? `<section class="sources"><h2>Sources</h2><ul>${p.sources.map((s) => `<li><a href="${s.url}" rel="nofollow noopener" target="_blank">${esc(s.title)}</a></li>`).join('')}</ul></section>` : ''}
${site.articleNote ? `<p class="note">${esc(site.articleNote)}</p>` : ''}
</article>${rail}</div>
${related.length ? `<div class="shead"><h2>More ${esc(p.category || 'like this')}</h2></div>${list(related)}` : ''}`;
    write(path.join(out, p.slug, 'index.html'), layout(site, { title: p.seoTitle || p.title, description: p.description, canonical: url, body, schema: postSchema(site, p, url), type: 'article', image: p.image, preload: p.type !== 'tool' ? p.image : undefined }));
    pages.push({ loc: url, lastmod: iso(p.updated) });
  }

  // categories
  const cats = [...new Set(posts.map((p) => p.category).filter(Boolean))];
  for (const c of cats) {
    const url = `${site.baseUrl}/category/${slugify(c)}/`;
    const items = posts.filter((p) => p.category === c);
    const body = `<p class="crumbs"><a href="/">Home</a></p><h1>${esc(c)}</h1>${list(items)}`;
    write(path.join(out, 'category', slugify(c), 'index.html'), layout(site, { title: c, description: `${c} on ${site.name}.`, canonical: url, body,
      schema: [{ '@context': 'https://schema.org', '@type': 'CollectionPage', name: c, url }] }));
    pages.push({ loc: url, lastmod: iso(items[0].updated) });
  }

  // home
  // restaurant logo picker (menuprices): built from every brand page, so new menus appear automatically
  let brandPicker = '';
  if (site._brandPosts && site._brandPosts.length) {
    const tiles = site._brandPosts.map((p) => {
      const key = p.slug.replace(/-menu-prices$/, '');
      const hasLogo = fs.existsSync(path.join(dir, 'static', 'logos', key + '.webp'));
      const mark = hasLogo
        ? `<img src="/logos/${key}.webp" alt="" width="96" height="56" loading="lazy" decoding="async">`
        : `<span class="mono" aria-hidden="true">${esc(p.listTitle.replace(/[^A-Za-z0-9]/g, '').slice(0, 2).toUpperCase())}</span>`;
      return `<a class="bp" href="/${p.slug}/" data-n="${esc(p.listTitle.toLowerCase())}">${mark}<span class="bn">${esc(p.listTitle)}</span></a>`;
    }).join('');
    brandPicker = `<style>.picker{margin:0 0 34px}.picker .ph{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;flex-wrap:wrap;margin:0 0 14px}.picker h2{margin:0;font-size:26px}.picker p{margin:4px 0 0;color:var(--muted);font-size:15px}.picker input{font:inherit;font-size:15px;padding:10px 14px;border:1px solid var(--line);background:var(--paper);color:var(--ink);border-radius:999px;min-width:240px}.bgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:10px}.bp{display:flex;flex-direction:column;align-items:center;gap:8px;padding:16px 8px 12px;background:var(--paper);border:1px solid var(--line);border-radius:12px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s,border-color .15s}.bp:hover,.bp:focus-visible{transform:translateY(-2px);border-color:var(--a);box-shadow:0 6px 18px rgba(0,0,0,.08)}.bp img{width:96px;height:56px;object-fit:contain}.bp .mono{width:56px;height:56px;display:flex;align-items:center;justify-content:center;border-radius:50%;background:var(--a);color:#fff;font-weight:700;font-size:22px}.bn{font-size:13.5px;font-weight:600;text-align:center;line-height:1.25}.bp.hide{display:none}.picker .none{display:none;color:var(--muted)}.picker small{display:block;margin-top:10px;color:var(--muted);font-size:12px}@media(max-width:560px){.bgrid{grid-template-columns:repeat(4,1fr);gap:8px}.bp{padding:10px 4px 8px;gap:6px}.bp img{width:100%;max-width:72px;height:40px}.bp .mono{width:40px;height:40px;font-size:16px}.bn{font-size:11.5px}.picker input{min-width:0;width:100%}}</style>
<section class="picker" aria-labelledby="pick-h"><div class="ph"><div><h2 id="pick-h">${esc(site.pickerTitle || 'Pick a restaurant')}</h2><p>${esc(site.pickerText || `Tap a logo to see its full menu with prices. ${site._brandPosts.length} chains and counting.`)}</p></div><input type="search" id="bpq" placeholder="Search restaurants" aria-label="Search restaurants"></div>
<div class="bgrid" id="bgrid">${tiles}</div><p class="none" id="bpnone">No match. See <a href="/restaurants/">all restaurants A to Z</a>.</p>
<small>Logos are trademarks of their owners and are shown only to identify each menu. ${esc(site.name)} is not affiliated with any brand.</small></section>
<script>(function(){var q=document.getElementById('bpq'),t=[].slice.call(document.querySelectorAll('#bgrid .bp')),n=document.getElementById('bpnone');q.addEventListener('input',function(){var v=q.value.trim().toLowerCase().replace(/[^a-z0-9 ]/g,''),k=0;t.forEach(function(a){var m=!v||a.getAttribute('data-n').replace(/[^a-z0-9 ]/g,'').indexOf(v)>-1;a.classList.toggle('hide',!m);if(m)k++});n.style.display=k?'none':'block'})})();</script>`;
  }
  const homeIntro = fs.existsSync(path.join(dir, 'home.md')) ? marked.parse(fs.readFileSync(path.join(dir, 'home.md'), 'utf8')) : '';
  const featured = posts.filter((p) => p.featured);
  let homeBody;
  if (site.mode === 'tool') {
    const main = posts.find((p) => p.slug === site.homeTool);
    const toolHtml = main ? main.html.split(/<h2[\s>]/)[0] : '';
    const tools = posts.filter((p) => p.type === 'tool');
    const guides = posts.filter((p) => p.type !== 'tool' && !(site.hideFromHome || []).includes(p.category));
    homeBody = `<section class="toolhero"><h1>${esc(site.h1 || site.name)}</h1><p class="lede">${esc(site.description)}</p></section>
${main ? `<h2 style="margin:28px 0 4px">${esc(main.listTitle || main.title)}</h2>` : ''}
${toolHtml}
${main ? `<p style="margin-top:-16px"><a href="/${main.slug}/">Read the full guide: how it works, examples and FAQs</a></p>` : ''}
${homeIntro}
${tools.length > 1 ? `<div class="shead"><h2>${esc(site.toolsTitle || 'All tools')}</h2></div>${list(tools)}` : ''}
${site.homeModule || ''}
${guides.length ? `<div class="shead"><h2>${esc(site.guidesTitle || 'Guides')}</h2><a href="/category/${slugify(guides[0].category)}/">All</a></div>${list(guides.slice(0, 8))}` : ''}`;
  } else {
    const lead = posts.find((p) => p.slug === site.heroPost) || featured[0] || posts[0];
    const side = posts.filter((p) => p !== lead).slice(0, 4);
    homeBody = `<h1 class="kicker" style="font-size:12px;margin:0 0 14px;letter-spacing:.11em">${esc(site.h1 || site.name)}</h1>
${brandPicker}<section class="hero"><a class="feature" href="/${lead.slug}/">${pic(lead, '', true)}<span class="card">${kick(lead)}<span class="t">${esc(lead.title)}</span><span class="d">${esc(lead.description)}</span></span></a>
<div class="side"><span class="h">${esc(site.sideTitle || 'Popular now')}</span>${side.map((p) => `<a href="/${p.slug}/">${pic(p)}<span>${kick(p)}<span class="t">${esc(p.listTitle || p.title)}</span></span></a>`).join('')}</div></section>
${site.homeModule || ''}
${homeIntro}
${posts.length < 6 ? `<div class="shead"><h2>${esc(site.latestTitle || 'Latest')}</h2></div>${list(posts)}` : cats.map((c) => { const items = posts.filter((p) => p.category === c); return `<div class="shead"><h2>${esc(c)}</h2><a href="/category/${slugify(c)}/">See all</a></div>${list(items.slice(0, 8))}`; }).join('')}`;
  }
  write(path.join(out, 'index.html'), layout(site, { title: site.name, description: site.description, canonical: site.baseUrl + '/', body: homeBody, image: (posts.find((p) => p.image) || {}).image,
    schema: [{ '@context': 'https://schema.org', '@type': 'WebSite', name: site.name, url: site.baseUrl + '/', description: site.description },
      { '@context': 'https://schema.org', '@type': 'Organization', name: site.name, url: site.baseUrl + '/' }] }));
  pages.unshift({ loc: site.baseUrl + '/', lastmod: posts[0] ? iso(posts[0].updated) : iso(new Date()) });

  if (site._brandPosts) {
    const az = [...site._brandPosts].sort((a, b) => a.listTitle.localeCompare(b.listTitle));
    const url = `${site.baseUrl}/restaurants/`;
    const groups = {};
    for (const p of az) { const L = /[a-z]/i.test(p.listTitle[0]) ? p.listTitle[0].toUpperCase() : '#'; (groups[L] = groups[L] || []).push(p); }
    const body = `<p class="crumbs"><a href="/">Home</a> / Restaurants</p><h1>All restaurant menus A to Z</h1><p class="lede">Every chain we cover, with full menu prices, combo prices and the source and date for each price. ${az.length} restaurants and counting.</p>
<p class="letters">${Object.keys(groups).map((L) => `<a href="#l-${L}">${L}</a>`).join('')}</p>
${Object.entries(groups).map(([L, arr]) => `<div class="shead" id="l-${L}"><h2>${L}</h2></div><ul class="azlist">${arr.map((p) => `<li><a href="/${p.slug}/"><strong>${esc(p.listTitle)} menu prices</strong><span>${esc(p.category)}</span></a></li>`).join('')}</ul>`).join('')}
<div class="shead"><h2>Browse with photos</h2></div>${cards(az)}`;
    const schema = [{ '@context': 'https://schema.org', '@type': 'CollectionPage', name: 'All restaurant menus A to Z', url, mainEntity: { '@type': 'ItemList', itemListElement: az.map((p, i) => ({ '@type': 'ListItem', position: i + 1, name: `${p.listTitle} menu prices`, url: `${site.baseUrl}/${p.slug}/` })) } },
      { '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: [{ '@type': 'ListItem', position: 1, name: 'Home', item: site.baseUrl + '/' }, { '@type': 'ListItem', position: 2, name: 'Restaurants', item: url }] }];
    write(path.join(out, 'restaurants', 'index.html'), layout(site, { title: 'All Restaurant Menus with Prices A to Z', description: `Menu prices for ${az.map((p) => p.listTitle).slice(0, 6).join(', ')} and ${Math.max(az.length - 6, 0)} more US restaurant chains, A to Z.`, canonical: url, body, schema }));
    pages.push({ loc: url, lastmod: iso(posts[0].updated) });
  }

  // standard pages
  const std = {
    about: { title: `About ${site.name}`, body: site.about || `${site.name} publishes ${site.description.charAt(0).toLowerCase() + site.description.slice(1)}` },
    contact: { title: 'Contact', body: `<p>Questions, corrections or ideas? Write to us using the form below. We read every message and fix reported errors quickly.</p>
<h2>Advertising and partnerships</h2><p>For advertising, sponsored and paid content partnerships, collaborations or anything else, email us at <a href="mailto:anujofficebox@gmail.com">anujofficebox@gmail.com</a>. We usually reply within two working days.</p>
<h2>Send us a message</h2>
<form name="contact" method="POST" data-netlify="true" netlify-honeypot="company" action="/thanks/" class="tool"><input type="hidden" name="form-name" value="contact"><p hidden><label>Leave empty <input name="company"></label></p>
<label>Name<input name="name" required></label><label>Email<input type="email" name="email" required></label><label>Message<textarea name="message" rows="5" style="width:100%;padding:10px;border:1px solid #CFCDC6;border-radius:8px;font-size:16px" required></textarea></label><p><button type="submit">Send</button></p></form>` },
    privacy: { title: 'Privacy policy', body: `<p>Last updated ${fmtDate('2026-12-01')}.</p><p>${esc(site.name)} collects the minimum information needed to run this website. If you subscribe or contact us, we store your email address and message to reply and to send the updates you asked for. You can unsubscribe at any time.</p><h2>Cookies and advertising</h2><p>We may show ads from Google and other partners. These partners may use cookies to show ads based on your visits to this and other websites. You can opt out of personalised advertising at <a href="https://adssettings.google.com" rel="nofollow">Google Ads Settings</a>.</p><h2>Analytics</h2><p>We use privacy-friendly analytics to understand which pages are useful. We do not sell personal data.</p><h2>Contact</h2><p>Use our <a href="/contact/">contact page</a> for any privacy request.</p>` },
    disclaimer: { title: 'Disclaimer', body: `<p>${esc(site.disclaimer || 'Information on this site is provided for general guidance and may change. Always confirm important details with the official source.')}</p>` },
    thanks: { title: 'Thank you', body: `<p>Thanks, we have received your details. <a href="/">Back to the home page</a>.</p>` },
  };
  for (const [k, v] of Object.entries(std)) {
    const url = `${site.baseUrl}/${k}/`;
    write(path.join(out, k, 'index.html'), layout(site, { title: v.title, description: `${v.title} for ${site.name}.`, canonical: url, body: `<article><h1>${esc(v.title)}</h1>${v.body.startsWith('<') ? v.body : `<p>${esc(v.body)}</p>`}</article>` }));
    if (k !== 'thanks') pages.push({ loc: url, lastmod: '2026-12-01' });
  }
  write(path.join(out, '404.html'), layout(site, { title: 'Page not found', description: 'Page not found', canonical: site.baseUrl + '/404', body: `<h1>Page not found</h1><p><a href="/">Go to the home page</a>.</p>` }));

  // sitemap, robots, rss, llms.txt
  write(path.join(out, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${pages.map((p) => `<url><loc>${p.loc}</loc><lastmod>${p.lastmod}</lastmod></url>`).join('\n')}\n</urlset>\n`);
  write(path.join(out, 'robots.txt'), site.indexable ? `User-agent: *\nAllow: /\n\nSitemap: ${site.baseUrl}/sitemap.xml\n` : `User-agent: *\nDisallow: /\n`);
  const rssItems = [...posts].sort((a, b) => new Date(b.date) - new Date(a.date)).slice(0, 30).map((p) => `<item><title>${esc(p.title)}</title><link>${site.baseUrl}/${p.slug}/</link><guid>${site.baseUrl}/${p.slug}/</guid><pubDate>${new Date(p.date).toUTCString()}</pubDate><description>${esc(p.description)}</description></item>`).join('');
  write(path.join(out, 'rss.xml'), `<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>${esc(site.name)}</title><link>${site.baseUrl}/</link><description>${esc(site.description)}</description>${rssItems}</channel></rss>`);
  write(path.join(out, 'llms.txt'), `# ${site.name}\n\n> ${site.description}\n\n## Pages\n${posts.map((p) => `- [${p.title}](${site.baseUrl}/${p.slug}/): ${p.description}`).join('\n')}\n`);
  write(path.join(out, 'netlify.toml'), `[build]\n  publish = "."\n  command = ""\n\n[[headers]]\n  for = "/*"\n  [headers.values]\n    X-Content-Type-Options = "nosniff"\n    Referrer-Policy = "strict-origin-when-cross-origin"\n${site.indexable ? '' : '    X-Robots-Tag = "noindex"\n'}`);
  const ch = (site.logoA || site.name)[0];
  write(path.join(out, 'favicon.svg'), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="${site.theme.accent}"/><text x="32" y="44" text-anchor="middle" font-family="Georgia,serif" font-size="38" font-weight="700" fill="#fff">${ch}</text></svg>`);
  copyDir(path.join(dir, 'static'), out);
  console.log(`${slug}: ${posts.length} posts, ${pages.length} urls -> dist/${slug}`);
}

const arg = process.argv[2];
// govguide.click is retired (301 redirects to legaldesire.com from a redirect-only deploy): never build it.
if (arg === 'govguide') { console.error('govguide is retired: see sites/govguide/RETIRED.md. Not building.'); process.exit(1); }
const slugs = (arg === 'all' || !arg ? fs.readdirSync(path.join(__dirname, 'sites')) : [arg]).filter((s) => s !== 'govguide');
slugs.forEach(buildSite);

import os, html, json
import pathlib
ROOT=str(pathlib.Path(__file__).resolve().parent)
E=html.escape
LI='https://www.linkedin.com/in/dan-wignall/'; GH='https://github.com/Wiggy-eth'; EM='danwig2@gmail.com'

P=[
 dict(slug='signal-story-engine',title='Signal → Story Engine',year='2026',kind='Content system · Automation',
  line='An AI content operation for a fleet-telematics company, built as a case study on Zenduit.',
  img='story-engine.jpg',alt='Signal to Story Engine overview page',img2=('alert-triage.jpg','Alert triage tool ranking 26 sample fleet alerts down to 6 interruptions'),
  tools='Python, JavaScript, GitHub Actions, scheduled AI routines, Higgsfield video briefs',
  links=[('Live system','https://wiggy-eth.github.io/signal-story-engine/'),('Alert triage tool','https://wiggy-eth.github.io/signal-story-engine/alerts/'),('Code','https://github.com/Wiggy-eth/signal-story-engine')],
  stats=[('6','steps in the loop'),('70','automated tests'),('0','company figures used')],
  sections=[
   ('The problem','A fleet-software company hears a lot: customer questions, industry news, what resellers are asked. Most content is still planned from a calendar instead, and claims about driver safety and privacy are easy to get wrong in public.'),
   ('What I built','A six-step loop. It sweeps 10 public feeds, scores each signal on seven dimensions, and drafts posts, partner kits, a newsletter and video briefs. A claim gate blocks any unverified number, then the work is published, and replies are harvested back in as new signals. The step that feeds back into the start is what makes it an engine rather than a content calendar.'),
   ('What actually runs','A weekly signal sweep on GitHub Actions that commits a dated digest. A claim gate that fails the build when a number appears without a source. A live alert-triage tool that ranks fleet alerts by how fast they start costing something, and shows its arithmetic.'),
   ('Results','The claim gate failed four of the project\'s own assets the first time it ran. One finished LinkedIn post is deliberately left blocked, because its key number couldn\'t be sourced. No figure anywhere is attributed to Zenduit or its customers. Company facts are flagged for checking, and one was retired after it couldn\'t be confirmed.'),
   ('What I learned','Offline tests can\'t see the real world. On the first live run, 8 of 16 feeds refused automated clients, and none of the tests could have known. Each dead feed is now recorded with the date it was checked instead of quietly patched over.')]),
 dict(slug='signal-tools',title='Signal Tools',year='2026',kind='Automation · Web tools',
  line='Three small automations: a weekly news and markets digest, a claim checker for writing, and a notification ranker.',
  img='signal-digest.jpg',alt='Signal digest page with market movers and ranked headlines',img2=('notification-triage.jpg','Notification triage tool ranking 20 sample notifications down to 3 interruptions'),
  tools='Python standard library, Node.js, GitHub Actions, GitHub Pages',
  links=[('Live digest','https://wiggy-eth.github.io/signal-tools/'),('Triage tool','https://wiggy-eth.github.io/signal-tools/triage/'),('Code','https://github.com/Wiggy-eth/signal-tools')],
  stats=[('24','news feeds read weekly'),('17','tickers tracked'),('240','automated tests')],
  sections=[
   ('The problem','Forty open tabs every Monday, writing that makes claims nobody checked, and notifications that all arrive with the same urgency.'),
   ('What I built','<b>Digest</b> reads 24 feeds and a 17-ticker watchlist every Monday. It ranks what it finds and publishes it as a searchable page, with a short email that points to it. Every item shows the four scores behind its rank. <b>Receipts</b> reads writing back to you and flags every sentence someone could ask you to back up: numbers, superlatives and "studies show". <b>Triage</b> ranks notifications by cost and urgency. On the sample inbox, 20 notifications become 3 interruptions.'),
   ('Design choices','A feed or ticker that fails is named on the page, never silently dropped. Sources rank by how close they are to the event, not by prestige. The email is only an overview, built to work in every mail client, and everything interactive lives on the page.'),
   ('What I learned','The first price source returned nothing usable from the build servers, 0 of 17 tickers, while every offline test passed. Switching to Yahoo got all 17. Because the code already refused to read an error page as data, a bad week could never look like a flat one.')]),
 dict(slug='car-photos',title='Car Photos and Videos',year='2026',kind='Photography · Short video',
  line='Phone photos and two fast-cut vertical edits of a 1991 BMW and a 2012 Audi S4, through rain, leaves, frost and snow.',
  img='car-photos.jpg',alt='Grey Audi S4 parked on fallen orange maple leaves',
  more='See the photos and videos',tools='Phone camera, AI video editing tools',links=[],
  videos=[('audi-s4','2012 Audi S4','Snow, rain, autumn leaves and northern lights, cut to the beat.'),('bmw-1991','1991 BMW','Snow, the engine bay and a red-lit barn, cut to the beat.')],
  music='Music: “Relativity” by 1000 Handz (1000Handz.com), trimmed, <a href="https://freemusicarchive.org/music/1000-handz/cc-by-free-to-use-drum-bass-instrumentals/relativity/" target="_blank" rel="noopener">from Free Music Archive</a>, used under <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>.',
  photos=[('audi-s4-floor-mat-snow','Driver side of an Audi S4 with snow on the ridged black floor mat'),
   ('audi-s4-autumn-leaves','Front of a grey Audi S4 on fallen orange maple leaves'),
   ('audi-s4-tail-lights-snow','Audi S4 at night with its tail lights turning the snow red'),
   ('audi-s4-snowy-bridge','Close view of an Audi S4 headlight and grille beside a snowy steel bridge'),
   ('bmw-1991-leaves-on-hood','White 1991 BMW with leaves on its open hood and headlights on'),
   ('bmw-1991-red-barn','1991 BMW beside a barn at night in red light'),
   ('audi-s4-frosted-rings','Audi rings on a trunk covered in thick frost'),
   ('audi-s4-northern-lights','Audi S4 at the roadside under red and green northern lights')],
  sections=[
   ('How they were made','I shot every photo and clip on my phone. The videos were edited with AI tools, which timed the cuts to the music and added the speed ramps, transitions and colour. None of the images or footage are AI-generated, and licence plates are covered.')]),
 dict(slug='trading-research-lab',title='Trading Research Lab',year='2026',kind='Data · Automation · Research',
  line='A paper-trading system that tests strategies against real costs before any money is at risk.',
  img='trading-dashboard.jpg',alt='Dashboard of paper-trading books, each with its test result',
  tools='Python, broker and exchange APIs (Interactive Brokers paper, TradeLocker demo, Hyperliquid), background services, local dashboard',
  links=[],private='Code is private. Everything runs on paper or demo accounts.',
  stats=[('25+','ideas tested'),('2001–2026','data where available'),('$0','real money at risk')],
  sections=[
   ('The problem','Most trading strategies look good in a backtest and fail once costs, slippage and hindsight are counted. I wanted a way to find that out before risking money, not after.'),
   ('What I built','A copy-trading bot that runs as a background service with a local dashboard, with tabs for each bot, the research results and the logs. A strategy lab where every idea gets its pass rule committed before the test runs. Paper books for the ideas that pass. And a "front test" journal, where live calls are saved to version control before the outcome is known.'),
   ('Results','Most ideas failed once costs were counted, across stocks, ETFs, forex, crypto, options and prediction markets. Opening-range breakouts had no edge. Forex trend-following lost money from 2014 to 2026. A model reading 38 indicators was slightly right before costs but not after. A few passed, including a crypto cash-and-carry trade and a 2× S&P 500 rule that only holds the index above its 200-day average, and those run on paper.'),
   ('What I learned','Hindsight hides in the stock list. One rule made 21% a year on a list of today\'s big winners, and under 1% on the stocks my broker actually offers. Writing the pass rule first is what stops me from moving the goalposts.')]),
 dict(slug='business-idea-lab',title='Business Idea Lab',year='2026',kind='Business analysis · Automation',
  line='A desk-testing tool that checks small-business ideas against real fees and ad costs before spending anything.',
  img=None,panel=('20','business ideas scored against the same pass rules'),
  tools='Python, sourced fee and ad-cost data, Claude Code skills',
  links=[],private='Code is private.',
  stats=[('20','ideas scored'),('5','platforms\' fees modelled'),('CAD 1,500','maximum start-up cost')],
  sections=[
   ('The problem','Online business ideas are sold on their upside. Fees, ad costs and payback time decide whether they work, and those are rarely shown together.'),
   ('What I built','Dated, sourced fee models for Amazon.ca FBA, Shopify, Etsy, eBay.ca and Amazon KDP, plus ad-cost benchmarks. Each idea is scored on reliability, how much it can run itself, capital, evidence, safety and speed. The pass rules are a margin of at least 10% at median ad costs, under CAD 1,500 to start, payback within six months, and at least CAD 20 an hour for the time it takes.'),
   ('Results','Dropshipping, online arbitrage and Amazon FBA private label all failed. Private label alone needed about CAD 2,600 to 4,300 to start. KDP puzzle books and Etsy digital downloads couldn\'t be settled on paper, so they would need a small real-world test.'),
   ('What I learned','The fee table decides more than the product idea does. Putting every platform\'s costs in one model made the comparisons fair and fast.')]),
]

HEAD='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap bar">
  <a class="home" href="{base}">Dan Wignall</a>
  <nav aria-label="Main"><a href="{base}#work">Work</a><a href="{base}#resume">Résumé</a><a href="{base}#about">About</a><a href="{base}#contact">Contact</a></nav>
</div></header>
'''
FOOT='''<footer class="site"><div class="wrap bar">
  <span>© <span class="yr">2026</span> Dan Wignall</span>
  <nav aria-label="Footer"><a href="mailto:{em}">{em}</a><a href="{li}" target="_blank" rel="noopener">LinkedIn</a><a href="{gh}" target="_blank" rel="noopener">GitHub</a></nav>
</div></footer>
<script>{{for(const e of document.querySelectorAll('.yr'))e.textContent=new Date().getFullYear()}}</script>
</body>
</html>
'''.format(em=EM,li=LI,gh=GH)

def thumb(p,base):
    if p['img']:
        return f'<img src="{base}clips/{p["img"]}" alt="{E(p["alt"])}" width="960" height="600" loading="lazy">'
    n,t=p['panel']
    return f'<div class="panel" aria-hidden="true"><b>{E(n)}</b><span>{E(t)}</span></div>'

# home
rows=''.join(f'''
    <li><a class="proj" href="projects/{p["slug"]}/">
      <div class="th">{thumb(p,"")}</div>
      <div class="pt"><span class="meta">{E(p["kind"])} · {p["year"]}</span><h3>{E(p["title"])}</h3><p>{E(p["line"])}</p><span class="more">{E(p.get("more","Read the case study"))} <span aria-hidden="true">→</span></span></div>
    </a></li>''' for p in P)
CV=dict(
 exp=[
  ('Nov 2025 – Present','Catering Team Member','Fergies Fine Foods · also Jul 2021 – Sep 2022','Work with clients to pin down what each event needs, prepare and organize event materials, and help train new hires.'),
  ('Aug 2023 – May 2025','Lead Technician','Gladiator Pro Wash','Led a service crew, gave customers on-site quotes and suggested add-ons that fit what they needed.'),
  ('Sep 2022 – Aug 2023','Line Cook','Elora Brewing Company','Kept quality and timing consistent on a small team through busy services.'),
 ],
 edu=[
  ('Sep 2025 – Apr 2028','Business Administration – Marketing (Co-op)','Conestoga College · Advanced Diploma · Program GPA 3.71',None,
   [('Sales','A+'),('Marketing Plans & Presentations','A+'),('Professional Writing Skills for Business','A+'),('Marketing Research','A'),('Business Mathematics I','A+'),('Professional Selling','In progress')]),
  ('Dec 2026','Claude Academy course badges','Anthropic · AI Fluency: Framework and Foundations, Claude 101, Claude Code 101','Three Anthropic courses on working with AI: the 4D framework for AI fluency, using Claude day to day, and building with Claude Code.',[],[('Verify AI Fluency','https://academy.claude.com/verify/ceb6a7d8808b62d0f643c6bac1ba48d3'),('Verify Claude 101','https://academy.claude.com/verify/28e640ab563a07957f9dddb936da87cd'),('Verify Claude Code 101','https://academy.claude.com/verify/f71588d1c866b360d1ed91ba1aeb53eb')]),
  ('Dec 2026','Email Marketing Simternship®','Conestoga College · Certificate of Completion','Built email marketing sequences in a hands-on simulation: chose the emails and the triggers that start each sequence, scheduled the sends, set if/then branches for when people leave, and tuned the sequence on its key metrics.',[]),
 ],
 skills=[
  ('Sales and clients',['Customer relations','Client communication','Relationship building','Sales support','On-site quoting','Upselling and cross-selling']),
  ('Marketing',['Marketing plans and presentations','Marketing research','Email marketing sequences','Content strategy','Market and competitor monitoring']),
  ('Leadership and operations',['Team leadership','Event coordination','Training new hires','Problem solving']),
  ('Tools',['Microsoft Excel','Microsoft Word','Microsoft PowerPoint']),
  ('Technical',['Claude Code','Python','GitHub Actions','HTML, CSS and JavaScript']),
 ])
def item(w,t,o,n,c=(),link=None):
    crs=''.join(f'<li><span>{E(x)}</span><b{"" if g[0] in "ABCDF" else " class=ip"}>{E(g)}</b></li>' for x,g in c)
    lk=('<p class="vlinks">'+''.join(f'<a class="vlink" href="{E(u)}" target="_blank" rel="noopener">{E(t)} <span aria-hidden="true">↗</span></a>' for t,u in link)+'</p>') if link else ''
    return f'<li><span class="when">{E(w)}</span><h4>{E(t)}</h4><p class="org">{E(o)}</p>'+(f'<p>{E(n)}</p>' if n else '')+lk+(f'<p class="org">Course highlights</p><ul class="crs">{crs}</ul>' if crs else '')+'</li>'
exp=''.join(item(*e) for e in CV['exp'])
edu=''.join(item(*e) for e in CV['edu'])
sk=''.join(f'<div><h4>{E(k)}</h4><p>{E(", ".join(v))}</p></div>' for k,v in CV['skills'])
home=HEAD.format(title='Dan Wignall',desc='Dan Wignall, Business Administration – Marketing co-op student at Conestoga College, open to a winter 2027 co-op.',base='')+f'''<main id="main">
<section class="wrap intro">
  <h1>Dan Wignall</h1>
  <p class="lede">Business Administration – Marketing co-op student at Conestoga College. I build automations, research tools and content systems, and test them before I trust them.</p>
  <p class="status"><span class="dot" aria-hidden="true"></span>Open to a winter 2027 co-op</p>
  <div class="acts"><a class="btn solid" href="#work">See my work</a><a class="btn" href="#resume">Résumé</a><a class="btn" href="mailto:{EM}">Email me</a></div>
</section>
<section class="wrap" id="work">
  <h2>Work</h2>
  <ul class="projects">{rows}
  </ul>
</section>
<section class="wrap" id="resume">
  <h2>Résumé</h2>
  <div class="cvg">
    <div><h3>Experience</h3><ol class="tl">{exp}</ol></div>
    <div><h3>Education</h3><ol class="tl">{edu}</ol></div>
  </div>
  <h3>Skills</h3>
  <div class="skg">{sk}</div>
</section>
<section class="wrap split" id="about">
  <h2>About</h2>
  <div>
    <p>I'm in Conestoga College's Business Administration – Marketing co-op program, looking for a winter 2027 co-op in sales, business development, marketing or AI automation.</p>
    <p>I've worked customer-facing jobs since 2021, from catering events to leading a service crew and quoting jobs on site.</p>
    <p>Outside class I build things that run on their own. I use AI coding tools to build them. My part is deciding what to build, writing the tests it has to pass, and judging the results honestly, including when an idea fails.</p>
  </div>
</section>
<section class="wrap split" id="contact">
  <h2>Contact</h2>
  <div>
    <ul class="contact">
      <li><span>Email</span><a href="mailto:{EM}">{EM}</a></li>
      <li><span>LinkedIn</span><a href="{LI}" target="_blank" rel="noopener">in/dan-wignall</a></li>
      <li><span>GitHub</span><a href="{GH}" target="_blank" rel="noopener">Wiggy-eth</a></li>
    </ul>
    <button class="btn solid" id="copy" type="button" data-email="{EM}">Copy email</button>
  </div>
</section>
</main>
<script>{{const b=document.getElementById('copy');b.addEventListener('click',()=>{{const d=t=>{{b.textContent=t;setTimeout(()=>b.textContent='Copy email',2000)}};try{{navigator.clipboard.writeText(b.dataset.email).then(()=>d('Copied'),()=>d('Select the address to copy'))}}catch(e){{d('Select the address to copy')}}}})}}</script>
'''+FOOT
open(f'{ROOT}/index.html','w').write(home)

for i,p in enumerate(P):
    prev=P[(i-1)%len(P)]; nxt=P[(i+1)%len(P)]; base='../../'
    links=''.join(f'<a class="btn" href="{u}" target="_blank" rel="noopener">{E(t)} <span aria-hidden="true">↗</span></a>' for t,u in p['links'])
    if p.get('private'): links+=f'<span class="private">{E(p["private"])}</span>'
    stats=''.join(f'<div><b>{E(n)}</b><span>{E(t)}</span></div>' for n,t in p.get('stats',()))
    stats=f'<div class="stats">{stats}</div>' if stats else ''
    media=''
    if p.get('videos'):
        c=f'{base}clips/cars/'
        media='<h2 class="mh">Videos</h2><div class="vids">'+''.join(f'<figure><video controls playsinline preload="none" poster="{c}{f}-poster.jpg" width="720" height="1280" aria-label="{E(t)} video"><source src="{c}{f}.mp4" type="video/mp4"></video><figcaption><b>{E(t)}</b> {E(n)}</figcaption></figure>' for f,t,n in p['videos'])+f'</div><p class="credit">{p["music"]}</p><h2 class="mh">Photos</h2><div class="pics">'+''.join(f'<a href="{c}{f}.jpg" target="_blank" rel="noopener"><img src="{c}{f}.jpg" alt="{E(a)}" width="1200" height="1600" loading="lazy"></a>' for f,a in p['photos'])+'</div>'
    parts=[f'<section class="split"><h2>{E(h)}</h2><p>{b}</p></section>' for h,b in p['sections']]
    if p.get('img2'):
        f2,a2=p['img2'];parts.insert(3,f'<figure class="shot"><img src="{base}clips/{f2}" alt="{E(a2)}" width="960" height="600" loading="lazy"><figcaption>{E(a2)}. Sample data, not real alerts.</figcaption></figure>')
    secs=''.join(parts)
    fig=f'<figure class="shot">{thumb(p,base)}</figure>' if p['img'] else ''
    page=HEAD.format(title=f'{p["title"]} · Dan Wignall',desc=p['line'],base=base)+f'''<main id="main" class="wrap case">
  <a class="back" href="{base}#work"><span aria-hidden="true">←</span> All work</a>
  <span class="meta">{E(p["kind"])} · {p["year"]}</span>
  <h1>{E(p["title"])}</h1>
  <p class="lede">{E(p["line"])}</p>
  {f'<div class="acts">{links}</div>' if links else ''}
  {stats}
  {media or fig}
  {secs}
  <section class="split"><h2>Tools</h2><p>{E(p["tools"])}</p></section>
  <nav class="pager" aria-label="More projects">
    <a href="{base}projects/{prev["slug"]}/"><span>← Previous</span>{E(prev["title"])}</a>
    <a class="mid" href="{base}#work">All work</a>
    <a class="nx" href="{base}projects/{nxt["slug"]}/"><span>Next →</span>{E(nxt["title"])}</a>
  </nav>
</main>
'''+FOOT
    os.makedirs(f'{ROOT}/projects/{p["slug"]}',exist_ok=True)
    open(f'{ROOT}/projects/{p["slug"]}/index.html','w').write(page)
print('built',len(P))

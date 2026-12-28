#!/usr/bin/env python3
"""Generate the local-first fictional Atelier Hours workshop almanac."""
import argparse,datetime,html,json,re,shutil
from pathlib import Path
from urllib.parse import urlparse,urljoin
ROOT=Path(__file__).resolve().parents[1];SRC=ROOT/'src'
E=lambda v:html.escape(str(v),quote=True)
SAFE=re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
ARROW='<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BACK='<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M20 12H5m6 6-6-6 6-6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
MENU='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
def minute(v):
    if not re.fullmatch(r'(?:[01][0-9]|2[0-3]):[0-5][0-9]',v):raise ValueError('Clock must be HH:MM')
    a,b=map(int,v.split(':'));return a*60+b
def duration(n):return f'{n//60}h {n%60:02}m'
def validate(d):
    base=urlparse(d['base_url'])
    if base.scheme!='https' or not base.netloc or not base.path.endswith('/') or base.query or base.fragment:raise ValueError('Use intended HTTPS base URL with trailing slash')
    classes={}
    for c in d['classes']:
        if not SAFE.fullmatch(c['slug']) or c['slug'] in classes:raise ValueError('Invalid duplicate class slug')
        if not all(isinstance(c[k],str) and c[k].strip() for k in ['number','title','category','level','summary','description','outcome','materials','access']):raise ValueError('Class content required')
        if not (SRC/'assets'/f"{c['slug']}.svg").is_file() or not c['steps']:raise ValueError('Class art and steps required')
        classes[c['slug']]=c
    dates=set()
    for day in d['days']:
        if datetime.date.fromisoformat(day['date']).isoformat()!=day['date'] or day['date'] in dates:raise ValueError('Invalid day')
        dates.add(day['date'])
    seen=set()
    for s in d['sessions']:
        if not SAFE.fullmatch(s['id']) or s['id'] in seen or s['class'] not in classes or s['date'] not in dates or minute(s['start'])>=minute(s['end']):raise ValueError('Invalid synthetic session')
        seen.add(s['id'])
    if not all(any(x['class']==slug for x in d['sessions']) for slug in classes):raise ValueError('Every class needs a sample session')
class Site:
    def __init__(self,d,out):
        self.d=d;self.out=out;self.routes=[]
        self.classes={c['slug']:c for c in d['classes']}
        self.days={day['date']:day for day in d['days']}
        self.sessions=[]
        for s in sorted(d['sessions'],key=lambda s:(s['date'],s['start'],s['id'])):
            c=self.classes[s['class']];self.sessions.append(dict(**s,title=c['title'],category=c['category'],level=c['level'],duration=minute(s['end'])-minute(s['start'])))
    def doc(self,path,title,description,body,current='',image='paper-rhythm.svg',not_found=False):
        pre='../'*(len(Path(path).parts)-1)
        if not_found:pre=urlparse(self.d['base_url']).path
        href=lambda x:E(pre+x)
        name=E(self.d['brand']);canonical=urljoin(self.d['base_url'],path.removesuffix('index.html')) if not not_found else ''
        nav=''.join(f'<a href="{href(p)}"'+(' aria-current="page"' if current==k else '')+f'>{label}</a>' for label,p,k in [('Classes','classes/','classes'),('Schedule','schedule/','schedule'),('About','about/','about')])
        agenda_current=' aria-current="page"' if current=='agenda' else ''
        ld=''
        if canonical:
            schema={'@context':'https://schema.org','@type':'WebPage','name':title,'description':description,'url':canonical,'isPartOf':{'@type':'WebSite','name':self.d['brand'],'url':self.d['base_url']}}
            ld='<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False).replace('<',r'\u003c')+'</script>'
        meta=f'<link rel="canonical" href="{E(canonical)}"><meta property="og:url" content="{E(canonical)}">' if canonical else '<meta name="robots" content="noindex">'
        return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)} | {name}</title>
<meta name="description" content="{E(description)}">{meta}<meta property="og:type" content="website"><meta property="og:title" content="{E(title)} | {name}"><meta property="og:description" content="{E(description)}"><meta property="og:image" content="{E(urljoin(self.d['base_url'],'assets/'+image))}"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#f8f1dc">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'">
<link rel="icon" href="{href('assets/favicon.svg')}" type="image/svg+xml"><link rel="stylesheet" href="{href('assets/style.css')}">{ld}<script type="module" src="{href('assets/app.mjs')}"></script></head><body>
<a class="skip" href="#main">Skip to content</a><div class="topline"><div class="wrap"><span>Fictional workshop almanac / Study edition 01</span><span>Local agenda only · No bookings</span></div></div>
<header class="header"><div class="wrap nav"><a class="brand" href="{href('index.html')}" aria-label="{name} home">{name}<i>.</i></a><nav class="links" id="main-nav" aria-label="Main navigation">{nav}</nav><a class="agenda-chip" href="{href('agenda/')}"{agenda_current}>My agenda <span data-agenda-count class="badge-count" aria-label="Selected sessions">0</span></a><button class="menu-toggle" data-menu-toggle type="button" aria-label="Open navigation" aria-controls="main-nav" aria-expanded="false" hidden>{MENU}</button></div></header>
<main id="main" tabindex="-1">{body}</main>
<footer class="footer"><div class="wrap"><div class="footer-top"><div><p class="eyebrow">Study edition 01</p><h2>Keep making<br>room.</h2></div><a class="button" href="{href('schedule/')}">Explore the model schedule {ARROW}</a></div><div class="footer-bottom"><a class="brand" href="{href('index.html')}">{name}<i>.</i></a><p>Fictional educational template. No sessions are available to book, no payments or personal data are accepted.</p><div class="footer-links"><a href="{href('about/')}">About the demo</a><a href="{href('privacy/')}">Privacy</a></div></div></div></footer></body></html>'''
    def put(self,path,title,description,body,current='',**kwargs):
        f=self.out/path;f.parent.mkdir(exist_ok=True,parents=True);f.write_text(self.doc(path,title,description,body,current,**kwargs))
        if not kwargs.get('not_found'):self.routes.append(path)
    def img(self,c,pre='',lazy=True,decorative=False):
        alt='' if decorative else 'Original illustrative paper study for '+c['title']
        return f'<img src="{E(pre+"assets/"+c["slug"]+".svg")}" alt="{E(alt)}" width="1200" height="900" decoding="async"{" loading=lazy" if lazy else ""}>'
    def card(self,c,pre=''):
        search=' '.join([c['title'],c['category'],c['level'],c['summary']])
        sessions=[s for s in self.sessions if s['class']==c['slug']]
        return f'''<article class="workshop-card" data-filter-item data-search="{E(search)}" data-category="{E(c['category'])}" data-level="{E(c['level'])}"><a href="{E(pre+'classes/'+c['slug']+'/')}"><div class="art">{self.img(c,pre)}</div><div class="ticket-meta"><span class="tiny">Study {E(c['number'])} / {E(c['category'])}</span><span class="tiny">{E(c['level'])}</span></div><h3>{E(c['title'])}</h3><p>{E(c['summary'])}</p><span class="card-link">{len(sessions)} example sessions {ARROW}</span></a></article>'''
    def filters(self,schedule=False):
        options=lambda values,all_label:'<option value="all">'+E(all_label)+'</option>'+''.join(f'<option value="{E(v)}">{E(label)}</option>' for v,label in values)
        cats=sorted({c['category'] for c in self.d['classes']});levels=sorted({c['level'] for c in self.d['classes']})
        date=f'<label>Day<select data-filter="date">{options([(d["date"],d["label"]) for d in self.d["days"]],"All days")}</select></label>' if schedule else ''
        return f'''<div class="filters" data-filters hidden><label>Search<input data-search type="search" maxlength="120" placeholder="Find a study..." autocomplete="off"></label><label>Category<select data-filter="category">{options([(c,c) for c in cats],"All categories")}</select></label><label>Level<select data-filter="level">{options([(l,l) for l in levels],"All levels")}</select></label>{date}<button type="button" data-filter-reset>Reset filters</button><p class="filter-count" data-filter-count role="status" aria-live="polite"></p></div>'''
    def empty(self):return '<div class="empty" data-filter-empty hidden><h2>No matching studies.</h2><p>Try another category, date or shorter search.</p><button type="button" class="button ghost" data-empty-reset>Clear selection filters</button></div>'
    def status(self):return '<div class="status-box" data-agenda-status role="status" aria-live="polite">Selections are a private local practice agenda. They do not reserve a seat or register you.</div>'
    def row(self,s,pre='',detail=False):
        search=' '.join([s['title'],s['category'],s['level'],s['start'],s['end'],self.days[s['date']]['label']])
        info=f'<strong>{E(self.days[s["date"]]["label"])}</strong>' if detail else f'<a href="{E(pre+"classes/"+s["class"]+"/")}">{E(s["title"])}</a>'
        return f'''<li class="session-row" id="session-{E(s['id'])}" data-filter-item data-date="{E(s['date'])}" data-category="{E(s['category'])}" data-level="{E(s['level'])}" data-search="{E(search)}"><span class="session-clock">{E(s['start'])}–{E(s['end'])}</span><div class="session-info">{info}<span class="tiny">{E(s['category'])} / {E(s['level'])} / {duration(s['duration'])} · Example only</span></div><button type="button" class="session-action" data-session-toggle="{E(s['id'])}" aria-pressed="false" hidden>+ Add to my agenda</button></li>'''
    def home(self):
        visuals=''.join(f'<figure>{self.img(c,lazy=False)}<figcaption>{E(c["number"])} / {E(c["title"])}</figcaption></figure>' for c in self.d['classes'][:3])
        featured=''.join(self.card(c) for c in self.d['classes'][:3])
        tickets=''.join(f'<article class="day-ticket"><span class="tiny">{E(d["date"][5:7])} / STUDY DAY</span><span class="date-big">{E(d["date"][-2:])}</span><h3>{E(d["headline"])}</h3><p>{E(d["label"])} · Fictional</p><a href="schedule/?date={E(d["date"])}">Compare this day {ARROW}</a></article>' for d in self.d['days'])
        self.put('index.html','Make room for making',self.d['intro'],f'''<section class="hero"><div class="wrap"><div class="hero-top"><span class="register">Study edition / 01</span><span class="issue">05–07 February 2027 · Model dates</span></div><h1 class="hero-title">Make room <span>for making.</span></h1><div class="hero-bottom"><div><p class="lede">{E(self.d['intro'])}</p><div class="button-row"><a class="button" href="classes/">Browse the studies {ARROW}</a><a class="button ghost" href="schedule/">Compare sessions {ARROW}</a></div></div><div class="hero-index" aria-label="Three original illustrative workshop studies">{visuals}</div></div></div></section>
<div class="edition-bar"><div class="wrap"><span class="tiny">6 design studies / 12 fictional sessions / 3 model days</span><a href="agenda/">Build a private agenda {ARROW}</a></div></div><section class="section"><div class="wrap"><div class="heading"><div><p class="eyebrow">01 / The study rack</p><h2>Hands on paper.</h2></div><p>Six fictional visual-design exercises, each with a clear outcome, materials, accessible alternative and an example time slot. None is a real class offer.</p></div><div class="workshop-grid">{featured}</div><div class="button-row"><a class="button ghost" href="classes/">All six studies {ARROW}</a></div></div></section>
<section class="section almanac"><div class="wrap"><div class="heading"><div><p class="eyebrow">02 / The almanac</p><h2>Three days.<br>Make a plan.</h2></div><p>The fixed model sessions intentionally overlap. Compare them and assemble a local agenda that will reject conflicting time choices.</p></div><div class="day-grid">{tickets}</div></div></section>
<section class="section line"><div class="wrap"><div class="heading"><div><p class="eyebrow">03 / A useful template</p><h2>Plan, not book.</h2></div><p>Browse the study notes, make a personal example agenda, and clear or change it at any point. No sign-up, payment, enrolment or messages are sent.</p></div><a class="button" href="about/">How the demo works {ARROW}</a></div></section>''')
    def class_index(self):
        cards=''.join(self.card(c,'../') for c in self.d['classes'])
        self.put('classes/index.html','All workshop studies','Browse six fictional original paper and visual design classes.',f'''<div class="wrap page-title"><p class="eyebrow">Catalogue / Study rack</p><h1>Find your study.</h1><p class="lede">Original visual design exercises, with different disciplines and levels. Filter the six complete workshop descriptions and open one to see its example sessions.</p></div><section class="section"><div class="wrap" data-filter-scope="classes">{self.filters()}<div class="workshop-grid">{cards}</div>{self.empty()}</div></section>''','classes')
    def class_detail(self,c):
        steps=''.join(f'<li><span class="step-no">{i+1:02}</span><div><h3>{E(x["title"])}</h3><p>{E(x["text"])}</p></div></li>' for i,x in enumerate(c['steps']))
        rows=''.join(self.row(s,'../../',True) for s in self.sessions if s['class']==c['slug'])
        self.put('classes/'+c['slug']+'/index.html',c['title'],c['summary'],f'''<div class="wrap"><a class="crumb" href="../">{BACK} All studies</a><div class="detail-hero"><div class="detail-copy"><p class="eyebrow">Study {E(c['number'])} / {E(c['category'])}</p><h1>{E(c['title'])}</h1><p class="lede">{E(c['summary'])}</p><p>{E(c['description'])}</p><p class="tiny">Example level: {E(c['level'])} · Fictional study only</p><a class="button" href="#example-sessions">See example sessions {ARROW}</a></div><figure class="detail-art">{self.img(c,'../../',False)}<figcaption>Original illustrative plate / Study {E(c['number'])}</figcaption></figure></div></div>
<section class="section line"><div class="wrap"><div class="heading"><div><p class="eyebrow">The study sheet</p><h2>What you explore.</h2></div><p>Use this outline as a model of how an actual workshop detail page could explain the learning goal and sequence.</p></div><div class="study-layout"><aside><div><h2>Example outcome</h2><p>{E(c['outcome'])}</p></div><div><h2>Example materials</h2><p>{E(c['materials'])}</p></div><div><h2>Accessible alternative</h2><p>{E(c['access'])}</p></div></aside><ol class="steps" aria-label="Study sequence">{steps}</ol></div></div></section>
<section class="section line" id="example-sessions"><div class="wrap"><div class="heading"><div><p class="eyebrow">Schedule / Model only</p><h2>Example sessions.</h2></div><p>Choose a model time for your own private agenda. This does not reserve a class. Overlapping choices are rejected.</p></div>{self.status()}<ul class="session-list">{rows}</ul><div class="agenda-actions"><a class="button ghost" href="../../schedule/">Full model schedule {ARROW}</a><a class="button" href="../../agenda/">My local agenda {ARROW}</a></div></div></section>''','classes',image=c['slug']+'.svg')
    def schedule(self):
        groups=''
        for d in self.d['days']:
            rows=''.join(self.row(s,'../') for s in self.sessions if s['date']==d['date'])
            groups+=f'<section class="schedule-group" data-day-group><header class="schedule-day"><h2>{E(d["label"])}</h2><span class="tiny">{E(d["headline"])}</span></header><ul class="session-list">{rows}</ul></section>'
        self.put('schedule/index.html','Three-day model schedule','Compare twelve fictional workshop times and build a private conflict-checked agenda.',f'''<div class="wrap page-title"><p class="eyebrow">Almanac / 05–07 February 2027</p><h1>Time to make.</h1><p class="lede">Twelve fictional sessions, intentionally arranged with a few overlaps. Times are fixed model clock values, not live availability or real appointment times.</p></div><section class="section"><div class="wrap" data-filter-scope="schedule">{self.filters(True)}{self.status()}{groups}{self.empty()}<div class="agenda-actions"><span class="tiny">Compare by date, category and level. Touching session boundaries are allowed; same-day overlaps are not.</span><a class="button" href="../agenda/">Review local agenda {ARROW}</a></div></div></section>''','schedule')
    def agenda(self):
        self.put('agenda/index.html','Your private model agenda','Review selected fictional sessions, reject overlaps, and remove or clear local choices.',f'''<div class="wrap page-title"><p class="eyebrow">Personal / Local planner</p><h1>My agenda.</h1><p class="lede">A local list of the fictional sessions you selected. It is not a booking, calendar synchronisation or registration, and contains no personal information.</p></div><section class="section"><div class="wrap"><div class="agenda-overview"><div class="agenda-stat"><span class="tiny">Selected model sessions</span><strong data-agenda-count>0</strong></div><div class="agenda-stat"><span class="tiny">Total study time</span><strong data-agenda-total>0h 00m</strong></div></div>{self.status()}<div class="empty" data-agenda-empty><h2>No studies selected yet.</h2><p>Browse the fictional schedule, compare session times and add the ones you want to study.</p><a class="button" href="../schedule/">Open the schedule {ARROW}</a></div><div data-agenda-list></div><div class="agenda-actions"><p class="tiny">Only selected example session IDs may be stored in your own browser. Clear removes the selection. No data is sent.</p><button type="button" class="small-button" data-agenda-clear hidden>Clear agenda</button></div><noscript><p>The local agenda requires JavaScript. The static schedule remains readable without it.</p></noscript></div></section>''','agenda')
    def about(self):
        faq=[('Is this an actual workshop programme?','No. Every study, date and time is fictional template content. No real offering, instructor, price or reservation is represented.'),('What happens when I add a session?','The example session ID becomes part of your local agenda. It does not contact an organiser, register you or hold a seat.'),('How are conflicts checked?','Two intervals conflict only when they occur on the same model date and overlap in clock minutes. Sessions touching at their endpoints are allowed.'),('Can I change or clear my agenda?','Yes. Remove a selected study from the agenda, or clear the whole local list. If local storage is unavailable, the selection only remains on the current page.'),('What if JavaScript is unavailable?','The full catalogue, workshop details and example schedule remain visible. Local agenda controls are hidden because the planner requires JavaScript.'),('How do I use this for a real programme?','Replace the fictional content with your own accurate material and authorised assets. A real booking system is a separate integration requiring appropriate data handling and review.')]
        details=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in faq)
        self.put('about/index.html','About this study edition','The fictional workshop almanac’s local planner, content boundaries and frequently asked questions.',f'''<div class="wrap page-title"><p class="eyebrow">About / Study edition 01</p><h1>A little time to make.</h1><p class="lede">An original reusable workshop-catalogue template centred on describing useful visual exercises and comparing their example schedule.</p></div><section class="section"><div class="wrap prose"><h2>What this edition is.</h2><p>{E(self.d['intro'])}</p><p>Each class page explains the study question, outcome, three-step outline, ordinary sample materials and an accessible alternative. All imagery is authored geometric art. There are no fake profiles, testimonials, prices or scarcity claims.</p><h2>What it is not.</h2><p>It is not a live event website or workshop business. There is no booking, payment, account registration, calendar export, email or external integration. The planner only selects local fictional session IDs.</p><p><a href="../privacy/">Read the privacy boundary.</a></p></div></section><section class="section line"><div class="wrap"><div class="heading"><div><p class="eyebrow">Frequently asked questions</p><h2>Good to know.</h2></div><p>Clear boundaries help readers understand what this edition can and cannot do.</p></div><div class="faq-list">{details}</div></div></section>''','about')
    def privacy(self):
        self.put('privacy/index.html','Privacy','Explanation of the local-only synthetic agenda and privacy boundary.',f'''<div class="wrap page-title"><p class="eyebrow">Colophon / Privacy</p><h1>Privacy.</h1><p class="lede">This fictional template is deliberately local-first.</p></div><section class="section"><div class="wrap prose"><h2>Only sample session IDs</h2><p>The local agenda uses the browser storage key <code>atelier-hours-agenda-v1</code> for selected synthetic session IDs. There are no names, contact details, payments, messages or real reservations. Clear agenda deletes the selected list by replacing it with an empty array.</p><h2>Storage unavailable</h2><p>When local storage is blocked or fails, the page still supports agenda selection in memory, but it may not persist on another route or reload. Invalid or overlapping stored IDs are discarded by the model, not trusted.</p><h2>No third-party requests</h2><p>The template uses local scripts, styles and original SVG illustrations. No analytics, registration service, advertising or external font is included. Hosting providers may log normal web requests.</p><h2>Future integrations</h2><p>A real programme requires truthful content, appropriate rights, separate privacy review and a secure booking or payment service if needed. This page does not describe a future integration and is not legal advice.</p></div></section>''')
    def error(self):
        self.put('404.html','Page not found','This page is not part of the study edition.',f'''<section class="section error"><div class="wrap"><p class="eyebrow">Error / 404</p><h1>Off the rack.</h1><p class="lede">This page is not part of the study edition. Return to the catalogue or start from the homepage.</p><a class="button" href="{E(urlparse(self.d['base_url']).path)}">Return home {ARROW}</a></div></section>''',not_found=True)
    def build(self):
        self.out.mkdir(parents=True,exist_ok=True);assets=self.out/'assets';assets.mkdir(exist_ok=True)
        for p in (SRC/'assets').glob('*.svg'):shutil.copyfile(p,assets/p.name)
        for name in ['style.css','app.mjs','planner.mjs']:shutil.copyfile(SRC/name,assets/name)
        (assets/'schedule-data.mjs').write_text('export const sessions = '+json.dumps(self.sessions,ensure_ascii=False,sort_keys=True)+';\nexport const days = '+json.dumps(self.d['days'],ensure_ascii=False,sort_keys=True)+';\n')
        self.home();self.class_index()
        for c in self.d['classes']:self.class_detail(c)
        self.schedule();self.agenda();self.about();self.privacy();self.error()
        locs=''.join(f'<url><loc>{E(urljoin(self.d["base_url"],p.removesuffix("index.html")))}</loc></url>' for p in self.routes)
        (self.out/'sitemap.xml').write_text('<?xml version="1.0" encoding="utf-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+locs+'</urlset>\n')
        (self.out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+self.d['base_url']+'sitemap.xml\n')
        (self.out/'.nojekyll').write_text('')
        print(f'Built {len(self.routes)} canonical routes + 404, {len(self.classes)} workshop studies, {len(self.sessions)} fictional model sessions.')
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=ROOT/'site');args=ap.parse_args()
    d=json.loads((SRC/'catalog.json').read_text());validate(d);Site(d,args.output.resolve()).build()
if __name__=='__main__':main()

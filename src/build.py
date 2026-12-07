"""Erzeugt index.html (DE), en/index.html, fr/index.html und success.html.
Aufruf im Projektordner:  python3 src/build.py
"""
import html
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import LANGS, TABS  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://gg-consulting.netlify.app"
# Freie Bilder (Unsplash-Lizenz), über das Unsplash-CDN eingebunden. Eigene Fotos später in /img ablegen und hier ersetzen.
IMG = lambda pid, w: f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}&q=60"
IMG_HERO = "photo-1761507320645-b11a00bfcc34"   # Kabelbündel, heller Hintergrund
IMG_PROJ = ["photo-1589793463357-5fb813435467",  # Montagelinie
            "photo-1647427060118-4911c9821b82"]  # orange Industrieroboter
e = html.escape

CSS = """
:root{--navy:#0B2545;--navy-2:#13315C;--ink:#1B2533;--muted:#5B6677;--line:#E3E7EE;--bg:#FFFFFF;--soft:#F4F6FA;--accent:#B08D3C;--r:10px}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6;font-size:17px}
a{color:var(--navy-2)}
img,svg{display:block}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;background:#fff;padding:8px;z-index:99}
header{position:sticky;top:0;z-index:50;background:#fff;box-shadow:0 1px 0 var(--line)}
.top{display:flex;align-items:center;justify-content:space-between;gap:16px;height:68px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--navy);font-weight:700;font-size:18px;letter-spacing:.2px}
.brand small{display:block;font-weight:400;font-size:12px;color:var(--muted);letter-spacing:0}
.right{display:flex;align-items:center;gap:14px}
.langs{display:flex;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.langs a{padding:6px 10px;font-size:13px;font-weight:600;text-decoration:none;color:var(--muted)}
.langs a[aria-current]{background:var(--navy);color:#fff}
.btn{display:inline-block;padding:12px 20px;border-radius:8px;font-weight:600;text-decoration:none;border:2px solid var(--navy);font-size:16px;cursor:pointer;font-family:inherit}
.btn-p{background:var(--navy);color:#fff}.btn-p:hover{background:var(--navy-2)}
.btn-s{background:#fff;color:var(--navy)}.btn-s:hover{background:var(--soft)}
.top .btn{padding:8px 14px;font-size:14px}
nav.tabs{background:var(--navy)}
nav.tabs ul{display:flex;mask-image:linear-gradient(90deg,#000 88%,transparent);-webkit-mask-image:linear-gradient(90deg,#000 88%,transparent);list-style:none;overflow-x:auto;scrollbar-width:none}
nav.tabs ul::-webkit-scrollbar{display:none}
nav.tabs a{display:block;padding:13px 20px;color:#DCE3EE;text-decoration:none;font-weight:600;font-size:15px;white-space:nowrap;border-bottom:3px solid transparent}
nav.tabs a:hover{color:#fff;background:var(--navy-2)}
nav.tabs a[aria-current]{color:#fff;border-bottom-color:var(--accent);background:var(--navy-2)}
main{min-height:60vh}
section.panel{padding:56px 0;scroll-margin-top:130px}
.js section.panel{display:none}.js section.panel.on{display:block}
h1{font-size:clamp(32px,5vw,50px);line-height:1.12;color:var(--navy);letter-spacing:-.5px}
h2{font-size:clamp(26px,3.4vw,34px);line-height:1.2;color:var(--navy);margin-bottom:12px}
h3{font-size:19px;color:var(--navy);margin-bottom:6px}
.kicker{text-transform:uppercase;letter-spacing:1.5px;font-size:13px;font-weight:700;color:var(--accent);margin-bottom:14px}
.lead{font-size:19px;color:var(--muted);max-width:720px;margin:16px 0 28px}
.intro{color:var(--muted);max-width:760px;margin-bottom:32px}
.actions{display:flex;flex-wrap:wrap;gap:12px}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:44px;border-top:1px solid var(--line);padding-top:28px}
.facts b{display:block;font-size:30px;color:var(--navy)}.facts span{color:var(--muted);font-size:15px}
.band{background:var(--soft);border-radius:var(--r);padding:28px;margin:48px 0;border-left:4px solid var(--navy)}
.band h2{font-size:24px;margin-bottom:8px}
.grid{display:grid;gap:18px}
.g3{grid-template-columns:repeat(3,1fr)}.g2{grid-template-columns:repeat(2,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
.card{border:1px solid var(--line);border-radius:var(--r);padding:22px;background:#fff}
.card p{color:var(--muted);font-size:16px}
.card.main{border:2px solid var(--navy)}
.badge{display:inline-block;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:var(--accent);margin-bottom:8px}
ul.check{list-style:none;margin-top:14px}
ul.check li{padding:6px 0 6px 28px;position:relative;font-size:16px;border-top:1px solid var(--line)}
ul.check li:before{content:"";position:absolute;left:4px;top:13px;width:12px;height:7px;border-left:2px solid var(--navy);border-bottom:2px solid var(--navy);transform:rotate(-45deg)}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}
.chips span{background:var(--soft);border:1px solid var(--line);border-radius:999px;padding:7px 14px;font-size:15px;font-weight:600;color:var(--navy)}
.note{color:var(--muted);font-size:15px}
blockquote{margin-top:48px;padding:28px;border-radius:var(--r);background:var(--navy);color:#fff;font-size:20px;line-height:1.5}
blockquote cite{display:block;margin-top:12px;font-size:14px;font-style:normal;color:#C9D3E2}
h2.sub{font-size:24px;margin:52px 0 18px}
.va .card{border-top:3px solid var(--navy)}
.band.rep{background:var(--navy);color:#fff;border-left-color:var(--accent)}.band.rep h2{color:#fff}.band.rep .note{color:#C9D3E2}
.acc .no ul{list-style:none;margin-top:14px}.acc .no li{padding:6px 0 6px 28px;position:relative;font-size:16px;border-top:1px solid var(--line);color:var(--muted)}.acc .no li:before,.acc .no li:after{content:"";position:absolute;left:6px;top:17px;width:12px;height:2px;background:#B3261E;transform:rotate(45deg)}.acc .no li:after{transform:rotate(-45deg)}
ol.steps{list-style:none;display:grid;grid-template-columns:repeat(5,1fr);gap:14px;counter-reset:s}
ol.steps li{counter-increment:s;border-top:3px solid var(--navy);padding-top:12px}
ol.steps li:before{content:counter(s);font-weight:700;color:var(--accent);font-size:14px}
ol.steps b{display:block;color:var(--navy)}ol.steps span{color:var(--muted);font-size:15px}
.tl{list-style:none;border-left:2px solid var(--line);margin-left:8px}
.tl>li{position:relative;padding:0 0 26px 26px}
.tl>li:before{content:"";position:absolute;left:-7px;top:6px;width:12px;height:12px;border-radius:50%;background:#fff;border:3px solid var(--navy)}
.tl>li:last-child:before{background:var(--accent);border-color:var(--accent)}
.tl .when{font-size:13px;font-weight:700;color:var(--accent);text-transform:uppercase;letter-spacing:1px}
.tl p{color:var(--muted);font-size:16px}
.tile{border:1px solid var(--line);border-radius:var(--r);padding:18px;display:flex;align-items:center;gap:12px;font-weight:600;color:var(--navy);background:var(--soft)}
.tile i{width:10px;height:10px;border-radius:2px;background:var(--accent);flex:none}
form{display:grid;gap:14px}
label{font-size:14px;font-weight:600;color:var(--navy);display:grid;gap:6px}
input,select,textarea{font:inherit;font-size:16px;padding:11px 12px;border:1px solid #C9D1DC;border-radius:8px;background:#fff;color:var(--ink);width:100%}
textarea{min-height:130px;resize:vertical}
input:focus,select:focus,textarea:focus{outline:2px solid var(--navy-2);border-color:var(--navy-2)}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ct{display:grid;grid-template-columns:1.6fr 1fr;gap:32px;align-items:start}
dl.side{border:1px solid var(--line);border-radius:var(--r);padding:8px 22px}
dl.side div{padding:14px 0;border-bottom:1px solid var(--line)}dl.side div:last-child{border:0}
dl.side dt{font-size:13px;text-transform:uppercase;letter-spacing:1px;color:var(--muted)}dl.side dd{font-weight:600;color:var(--navy)}
footer{background:var(--navy);color:#C9D3E2;padding:28px 0;font-size:14px}
footer .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px}
footer a{color:#fff;margin-left:12px}
.hero{display:grid;grid-template-columns:1.2fr 1fr;gap:40px;align-items:center}
.hbg{position:absolute;z-index:-1;inset:-20px -40px -20px -40px;width:calc(100% + 80px);height:calc(100% + 40px);opacity:.8;filter:blur(1px)}
.hcol{position:relative;isolation:isolate;display:flex;align-items:center;justify-content:center;min-height:440px}
.hero figure{border-radius:var(--r);overflow:hidden;aspect-ratio:4/3;background:var(--soft)}
.hero img,.fig img{width:100%;height:100%;object-fit:cover}
.fig{border-radius:var(--r);overflow:hidden;border:1px solid var(--line);background:#fff}
.fig div{aspect-ratio:16/10;background:var(--soft)}.fig figcaption{padding:12px 16px;font-weight:600;color:var(--navy);font-size:15px}
@media(max-width:900px){.hero{grid-template-columns:1fr}.hbg{opacity:.45}.hcol{min-height:380px}}
.headline{font-weight:600;color:var(--navy-2);margin:-4px 0 18px;max-width:820px}
.bgintro{display:grid;grid-template-columns:1fr 1fr;gap:24px;max-width:980px;color:var(--ink)}
.bgintro p:first-child{font-size:19px;line-height:1.55}
.g4f{grid-template-columns:repeat(4,1fr);margin-top:28px}
.tl>li{padding-bottom:32px}
.tl .org{font-weight:600;color:var(--muted);margin:-2px 0 8px}
ul.pts{list-style:none}ul.pts li{position:relative;padding:3px 0 3px 18px;color:var(--ink);font-size:16px}
ul.pts li:before{content:"";position:absolute;left:2px;top:13px;width:6px;height:6px;border-radius:50%;background:var(--accent)}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}.tags span{font-size:12px;font-weight:700;color:var(--navy);background:var(--soft);border:1px solid var(--line);border-radius:4px;padding:3px 8px}
.hgcard{background:rgba(255,255,255,.92);backdrop-filter:blur(4px);border:1px solid var(--line);border-radius:10px;padding:14px 16px;box-shadow:0 8px 24px rgba(11,37,69,.12);min-width:300px;max-width:340px}
.hgcard b{color:var(--navy);font-size:15px}.hgcard small{color:var(--muted);font-size:12px}
.hgcard .sub{display:block;margin:2px 0 12px}.lv{list-style:none;display:grid;gap:6px;margin:2px 0 4px}.lv li{display:flex;gap:10px;align-items:center;font-size:13.5px;color:var(--ink);padding:7px 10px;border:1px solid var(--line);border-radius:7px;background:#fff}.lv li span{flex:none;font-size:11px;font-weight:700;color:#fff;background:var(--navy);border-radius:4px;padding:3px 7px}.lv li:last-child span{background:var(--accent)}.d8{display:grid;grid-template-columns:repeat(8,1fr);gap:4px;margin-bottom:12px}.d8 .d{font-size:11px;font-weight:700;text-align:center;padding:5px 0;border-radius:4px;background:var(--navy);color:#fff}.d8 .last{background:var(--accent)}.hgcard .st{display:inline-flex;align-items:center;gap:7px;margin-top:10px;font-size:13px;font-weight:700;color:#1E7B4F;background:#EAF5EF;border-radius:999px;padding:5px 11px}.hgcard .st i{width:8px;height:8px;border-radius:50%;background:#1E7B4F}
.hgcard ul{list-style:none;font-size:13px;color:var(--ink)}.hgcard li{padding:2px 0 2px 20px;position:relative}
.hgcard li:before{content:"";position:absolute;left:3px;top:7px;width:9px;height:5px;border-left:2px solid #1E7B4F;border-bottom:2px solid #1E7B4F;transform:rotate(-45deg)}
.wf h3{display:flex;gap:10px;align-items:center;font-size:17px}.wf h3 i{width:10px;height:10px;border-radius:2px;background:var(--accent);flex:none}
@media(max-width:600px){.hgcard{max-width:none}}
@media(max-width:700px){.facts{grid-template-columns:1fr 1fr;row-gap:20px}}
@media(max-width:900px){.bgintro{grid-template-columns:1fr}.g4f{grid-template-columns:1fr 1fr}.g3,.g4{grid-template-columns:1fr 1fr}ol.steps{grid-template-columns:1fr 1fr}.ct{grid-template-columns:1fr}}
@media(max-width:600px){body{font-size:16px}.top{height:60px}.brand small{display:none}.top .btn{display:none}
.g3,.g2,.g4,ol.steps,.row2{grid-template-columns:1fr}.facts{gap:8px}.facts span{font-size:13px;line-height:1.3;display:block}section.panel{padding:36px 0}nav.tabs a{padding:12px 14px}.facts b{font-size:26px}}
@media(prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}.js .rv{opacity:0;transform:translateY(16px);transition:opacity .55s ease,transform .55s ease}.js .rv.in{opacity:1;transform:none}.js section.panel.on{animation:pf .35s ease}@keyframes pf{from{opacity:0}to{opacity:1}}}
"""

JS = """
(function(){var ids=%s;function show(){var h=location.hash.slice(1);if(ids.indexOf(h)<0)h='start';
for(var i=0;i<ids.length;i++){var p=document.getElementById(ids[i]),t=document.querySelector('nav.tabs a[href="#'+ids[i]+'"]');
var on=ids[i]===h;p.classList.toggle('on',on);if(on){t.setAttribute('aria-current','page');try{t.scrollIntoView({inline:'center',block:'nearest'})}catch(x){}}else t.removeAttribute('aria-current');}
setTimeout(function(){window.scrollTo(0,0)},0);}
document.addEventListener('click',function(ev){var a=ev.target.closest('a[href^="#"]');if(!a)return;var h=a.getAttribute('href').slice(1);if(ids.indexOf(h)<0)return;ev.preventDefault();history.pushState(null,'','#'+h);show();});window.addEventListener('popstate',show);window.addEventListener('hashchange',show);show();if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}});},{rootMargin:'0px 0px -8%% 0px'});document.querySelectorAll('.card,.tl>li,.band,.facts>div,.chips,blockquote,ol.steps>li,.hgcard,.fig').forEach(function(el,i){el.classList.add('rv');el.style.transitionDelay=(i%%3)*70+'ms';io.observe(el);});}
document.querySelectorAll('.langs a').forEach(function(a){a.addEventListener('click',function(){if(location.hash)a.href=a.getAttribute('href')+location.hash;});});
})();
""" % str(TABS).replace("'", '"')

LOGO = ('<svg width="38" height="38" viewBox="0 0 38 38" aria-hidden="true"><rect width="38" height="38" rx="8" fill="#0B2545"/>'
        '<text x="19" y="25" text-anchor="middle" font-family="system-ui,Arial" font-size="15" font-weight="700" fill="#fff">GG</text>'
        '<rect x="9" y="29" width="20" height="2" fill="#B08D3C"/></svg>')


def hero_graphic(t):
    g = t["hero_g"]
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.4"/>' for x in range(10, 1120, 24) for y in range(10, 520, 24))
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.4"/>' for x in range(8, 640, 22) for y in range(8, 540, 22))
    bg = f'''<svg class="hbg" viewBox="0 0 640 540" preserveAspectRatio="xMidYMid meet" aria-hidden="true">
<defs><radialGradient id="glow" cx="50%" cy="50%" r="60%"><stop offset="0" stop-color="#DCE4EF"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
<filter id="fb"><feGaussianBlur stdDeviation="2.2"/></filter>
<rect width="640" height="540" fill="url(#glow)"/>
<g filter="url(#fb)" opacity=".5"><g transform="translate(470 108) rotate(-4)"><rect width="96" height="20" fill="#1B1B1B"/><rect y="20" width="96" height="20" fill="#DD0000"/><rect y="40" width="96" height="20" fill="#FFCE00"/></g>
<g transform="translate(24 380) rotate(3)"><rect width="96" height="62" fill="#E70013"/><circle cx="48" cy="31" r="18" fill="#fff"/><circle cx="50" cy="31" r="13" fill="#E70013"/><circle cx="54" cy="31" r="10.5" fill="#fff"/><path d="M51 31l9.5-3.1-5.9 8.1v-10l5.9 8.1z" fill="#E70013"/></g></g><g fill="#C9D3E2">{dots}</g>
<path d="M560 62 C 660 200, 640 470, 330 505 S 90 490, 70 478" fill="none" stroke="#B08D3C" stroke-width="3" stroke-dasharray="9 9"/>
<circle cx="560" cy="62" r="28" fill="#0B2545" opacity=".12"/><circle cx="560" cy="62" r="9" fill="#0B2545"/>
<circle cx="70" cy="478" r="28" fill="#0B2545" opacity=".12"/><circle cx="70" cy="478" r="9" fill="#0B2545"/>
<text x="526" y="58" text-anchor="end" font-size="21" font-weight="700" fill="#0B2545">{e(g["de"])}</text>
<text x="526" y="80" text-anchor="end" font-size="15" fill="#5B6677">{e(g["de_s"])}</text>
<text x="108" y="474" font-size="21" font-weight="700" fill="#0B2545">{e(g["tn"])}</text>
<text x="108" y="496" font-size="15" fill="#5B6677">{e(g["tn_s"])}</text>
<circle cx="618" cy="330" r="6" fill="#B08D3C"/></svg>'''
    levels = "".join(f'<li><span>{e(a)}</span>{e(q)}</li>' for a, q in g["lv"])
    card = f'''<div class="hgcard" aria-hidden="true"><b>{e(g["card"])}</b><small class="sub">{e(g["sub"])}</small><ol class="lv">{levels}</ol><span class="st"><i></i>{e(g["foot"])}</span></div>'''
    return bg, card


def li_check(items):
    return '<ul class="check">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def page(t):
    lang = t["lang"]
    hreflang = "".join(
        f'<link rel="alternate" hreflang="{L["lang"]}" href="{BASE}{L["path"]}">' for L in LANGS
    ) + f'<link rel="alternate" hreflang="x-default" href="{BASE}/">'
    langs = "".join(
        f'<a href="{L["path"]}" lang="{L["lang"]}"{" aria-current=\"true\"" if L is t else ""}>{L["lang"].upper()}</a>'
        for L in LANGS)
    tabs = "".join(f'<li><a href="#{i}">{e(n)}</a></li>' for i, n in zip(TABS, t["tabs"]))
    facts = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in t["facts"])
    benefits = "".join(f'<div class="card"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["benefits"])
    chips = "".join(f"<span>{e(c)}</span>" for c in t["expertise"])
    services = "".join(
        f'<article class="card{" main" if n == 0 else ""}"><span class="badge">{e(b)}</span><h3>{e(h)}</h3><p>{e(p)}</p>{li_check(items)}</article>'
        for n, (b, h, p, items) in enumerate(t["services"]))
    steps = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in t["process"])
    deliv = "".join(f'<div class="card"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["deliv"])
    timeline = "".join(
        f'<li><div class="when">{e(w)}</div><h3>{e(h)}</h3>'
        + (f'<p class="org">{e(o)}</p>' if o else '')
        + '<ul class="pts">' + "".join(f"<li>{e(x)}</li>" for x in pts) + '</ul>'
        + ('<div class="tags">' + "".join(f"<span>{e(g)}</span>" for g in tags) + '</div>' if tags else '')
        + '</li>' for w, h, o, pts, tags in t["timeline"])
    bgstats = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in t["bg_stats"])
    methods = "".join(f"<span>{e(m)}</span>" for m in t["methods"])
    audits = "".join(f'<div class="card"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["audits"])
    strengths = "".join(f'<div class="card"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["strengths"])
    projects = "".join(
        f'<article class="card{" main" if n == 0 else ""}"><span class="badge">{e(b)}</span><h3>{e(h)}</h3><p>{e(p)}</p></article>'
        for n, (b, h, p) in enumerate(t["projects"]))
    gallery = "".join(f'<div class="card wf"><h3><i></i>{e(a)}</h3><p>{e(d)}</p></div>' for a, d in t["gallery"])
    figs = "".join(f'<figure class="fig"><div><img src="{IMG(p, 800)}" loading="lazy" decoding="async" width="800" height="500" alt="{e(c)}"></div><figcaption>{e(c)}</figcaption></figure>' for p, c in zip(IMG_PROJ, t["img_caps"]))
    hg_bg, hg_card = hero_graphic(t)
    acc_no = "".join(f"<li>{e(x)}</li>" for x in t["acc_no"])
    va = "".join(f'<div class="card"><span class="badge">{n+1:02d}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for n, (a, b) in enumerate(t["va"]))
    evcols = "".join(f'<div class="card"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["ev_cols"])
    topics = "".join(f"<option>{e(o)}</option>" for o in t["topics"])
    side = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in t["side"])
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "ProfessionalService", "name": "GG Strategic Partners",
        "url": BASE + t["path"], "description": t["meta_desc"], "inLanguage": lang,
        "founder": {"@type": "Person", "name": "Ghassen Ghodhbani"},
        "areaServed": {"@type": "Country", "name": "Tunisia"},
        "knowsLanguage": ["de", "fr", "ar", "en"],
        "serviceType": [s[1] for s in t["services"]],
    }, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t["meta_title"])}</title>
<meta name="description" content="{e(t["meta_desc"])}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{BASE}{t["path"]}">
{hreflang}
<meta name="author" content="Ghassen Ghodhbani">
<meta name="google-site-verification" content="g8FsMMucWpcxclbnnsDNfc8kXAPtH_uLAEn5Zha1SG8">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}{t["path"]}">
<meta property="og:title" content="{e(t["meta_title"])}">
<meta property="og:description" content="{e(t["meta_desc"])}">
<meta property="og:locale" content="{t["locale"]}">
<meta property="og:site_name" content="GG Strategic Partners">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0B2545">
<link rel="icon" href="data:image/svg+xml,{LOGO.replace('#', '%23').replace('"', "'")}">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
<script>document.documentElement.className='js'</script>
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
<header>
 <div class="wrap top">
  <a class="brand" href="#start">{LOGO}<span>GG Strategic Partners<small>{e(t["brand_sub"])}</small></span></a>
  <div class="right"><nav class="langs" aria-label="Language">{langs}</nav><a class="btn btn-p" href="#kontakt">{e(t["cta"])}</a></div>
 </div>
 <nav class="tabs" aria-label="Menu"><div class="wrap"><ul>{tabs}</ul></div></nav>
</header>
<main id="main">

<section class="panel" id="start"><div class="wrap">
 <div class="hero"><div>
 <p class="kicker">{e(t["hero_kicker"])}</p>
 <h1>{e(t["hero_h1"])}</h1>
 <p class="lead">{e(t["hero_sub"])}</p>
 <div class="actions"><a class="btn btn-p" href="#kontakt">{e(t["btn_primary"])}</a><a class="btn btn-s" href="#leistungen">{e(t["btn_secondary"])}</a></div>
 </div><div class="hcol">{hg_bg}{hg_card}</div></div>
 <div class="facts">{facts}</div>
 <div class="band"><h2>{e(t["problem_h"])}</h2><p>{e(t["problem_p"])}</p></div>
 <h2>{e(t["va_h"])}</h2>
 <p class="intro">{e(t["va_lead"])}</p>
 <div class="grid g3 va">{va}</div>
 <div class="band rep"><h2>{e(t["rep_h"])}</h2><p>{e(t["rep_p"])}</p><p class="note" style="margin-top:10px">{e(t["rep_note"])}</p></div>
 <h2 class="sub">{e(t["benefits_h"])}</h2>
 <div class="grid g3">{benefits}</div>
 <h2 class="sub">{e(t["expertise_h"])}</h2>
 <div class="chips">{chips}</div>
 <p class="note">{e(t["expertise_note"])}</p>
 <blockquote>{e(t["quote"])}<cite>{e(t["quote_src"])}</cite></blockquote>
</div></section>

<section class="panel" id="leistungen"><div class="wrap">
 <h2>{e(t["svc_h"])}</h2>
 <p class="intro">{e(t["svc_intro"])}</p>
 <div class="grid g3">{services}</div>
 <h2 class="sub">{e(t["acc_h"])}</h2>
 <p class="intro">{e(t["acc_intro"])}</p>
 <div class="grid g2 acc"><div class="card no"><h3>{e(t["acc_no_h"])}</h3><ul>{acc_no}</ul></div><div class="card main yes"><h3>{e(t["acc_yes_h"])}</h3>{li_check(t["acc_yes"])}</div></div>
 <h2 class="sub">{e(t["process_h"])}</h2>
 <ol class="steps">{steps}</ol>
 <h2 class="sub">{e(t["deliv_h"])}</h2>
 <div class="grid g3">{deliv}</div>
 <div class="band"><h2>{e(t["conf_h"])}</h2><p>{e(t["conf_p"])}</p><p style="margin-top:10px">{e(t["conf_p2"])}</p></div>
 <p class="note">{e(t["price_note"])}</p>
 <p class="note" style="margin-top:6px">{e(t["cert_note"])}</p>
 <p style="margin-top:18px"><a class="btn btn-p" href="#kontakt">{e(t["cta"])}</a></p>
</div></section>

<section class="panel" id="werdegang"><div class="wrap">
 <p class="kicker">{e(t["bg_h"])}</p>
 <h2>{e(t["bg_name"])}</h2>
 <p class="headline">{e(t["bg_headline"])}</p>
 <div class="bgintro"><p>{e(t["bg_intro"])}</p><p>{e(t["bg_intro2"])}</p></div>
 <div class="facts g4f">{bgstats}</div>
 <h2 class="sub">{e(t["tl_h"])}</h2>
 <ol class="tl">{timeline}</ol>
 <h2 class="sub">{e(t["meth_h"])}</h2>
 <div class="chips">{methods}</div>
 <h2 class="sub">{e(t["audit_h"])}</h2>
 <div class="grid g2">{audits}</div>
 <h2 class="sub">{e(t["str_h"])}</h2>
 <div class="grid g4">{strengths}</div>
 <div class="band" style="margin-bottom:0"><p>{e(t["bg_cta"])}</p><p style="margin-top:14px"><a class="btn btn-p" href="#kontakt">{e(t["cta"])}</a></p></div>
</div></section>

<section class="panel" id="projekte"><div class="wrap">
 <h2>{e(t["proj_h"])}</h2>
 <p class="intro">{e(t["proj_intro"])}</p>
 <div class="grid g2">{projects}</div>
 <div class="grid g2" style="margin-top:18px">{figs}</div>
 <h2 class="sub">{e(t["gallery_h"])}</h2>
 <div class="grid g3">{gallery}</div>
</div></section>

<section class="panel" id="events"><div class="wrap">
 <h2>{e(t["ev_h"])}</h2>
 <p class="intro">{e(t["ev_intro"])}</p>
 <div class="grid g3">{evcols}</div>
 <p class="note" style="margin-top:22px"><a href="#kontakt">{e(t["ev_note"])}</a></p>
</div></section>

<section class="panel" id="kontakt"><div class="wrap">
 <h2>{e(t["ct_h"])}</h2>
 <p class="intro">{e(t["ct_intro"])}</p>
 <div class="ct">
  <form name="kontakt" method="POST" action="/success{'' if lang == 'de' else '-' + lang}" data-netlify="true" netlify-honeypot="bot-field">
   <input type="hidden" name="form-name" value="kontakt">
   <input type="hidden" name="subject" value="{e(t["f_subject"])}">
   <input type="hidden" name="sprache" value="{lang}">
   <p hidden><label>bot <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
   <div class="row2"><label>{e(t["f_name"])}<input name="name" required autocomplete="name"></label>
   <label>{e(t["f_company"])}<input name="unternehmen" autocomplete="organization"></label></div>
   <div class="row2"><label>{e(t["f_email"])}<input type="email" name="email" required autocomplete="email"></label>
   <label>{e(t["f_phone"])}<input type="tel" name="telefon" autocomplete="tel"></label></div>
   <label>{e(t["f_topic"])}<select name="thema" required><option value="" disabled selected>{e(t["f_choose"])}</option>{topics}</select></label>
   <label>{e(t["f_msg"])}<textarea name="nachricht" required placeholder="{e(t["f_msg_ph"])}"></textarea></label>
   <p class="note">{e(t["f_privacy"])}</p>
   <div><button class="btn btn-p" type="submit">{e(t["f_submit"])}</button></div>
  </form>
  <dl class="side">{side}</dl>
 </div>
</div></section>

</main>
<footer><div class="wrap"><span>&copy; 2026 GG Strategic Partners · {e(t["footer"])} · <a href="{t["legal_path"]}#impressum" style="margin:0">{e(t["legal_link"])}</a> · <a href="{t["legal_path"]}#datenschutz" style="margin:0">{e(t["privacy_link"])}</a></span><span>{langs.replace(' aria-current="true"', '')}</span></div></footer>
<script>{JS}</script>
</body>
</html>
"""


def success(t):
    back = t["path"]
    return f"""<!DOCTYPE html><html lang="{t["lang"]}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t["success_h"])} | GG Strategic Partners</title><meta name="robots" content="noindex">
<style>body{{font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;margin:0;min-height:100vh;display:grid;place-items:center;background:#F4F6FA;color:#1B2533;padding:20px}}
.c{{background:#fff;border:1px solid #E3E7EE;border-top:4px solid #0B2545;border-radius:10px;padding:40px;max-width:480px;text-align:center}}
h1{{color:#0B2545;font-size:26px;margin:0 0 10px}}p{{color:#5B6677}}a{{display:inline-block;margin-top:18px;background:#0B2545;color:#fff;padding:12px 20px;border-radius:8px;text-decoration:none;font-weight:600}}</style>
</head><body><div class="c"><h1>{e(t["success_h"])}</h1><p>{e(t["success_p"])}</p><a href="{back}">{e(t["success_back"])}</a></div></body></html>
"""


def legal(t):
    rows = lambda items: "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in items)
    return f"""<!DOCTYPE html><html lang="{t["lang"]}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t["legal_title"])} | GG Strategic Partners</title><meta name="robots" content="noindex,follow"><style>{CSS}
.legal dl{{border:1px solid var(--line);border-radius:var(--r);padding:6px 22px;margin:14px 0 18px}}.legal dl div{{padding:12px 0;border-bottom:1px solid var(--line)}}.legal dl div:last-child{{border:0}}
.legal dt{{font-weight:700;color:var(--navy)}}.legal dd{{color:var(--ink)}}.legal h2{{margin-top:36px}}</style></head>
<body><header><div class="wrap top"><a class="brand" href="{t["path"]}">{LOGO}<span>GG Strategic Partners</span></a><a class="btn btn-s" href="{t["path"]}">{e(t["back"])}</a></div></header>
<main class="wrap legal" style="padding:40px 20px 60px"><h1 style="font-size:32px">{e(t["legal_title"])}</h1>
<h2 id="impressum">{e(t["imp_h"])}</h2><dl>{rows(t["imp"])}</dl><p class="note">{e(t["imp_note"])}</p>
<h2 id="datenschutz">{e(t["dp_h"])}</h2><dl>{rows(t["dp"])}</dl><p class="note">{e(t["dp_date"])}</p></main>
<footer><div class="wrap"><span>&copy; 2026 GG Strategic Partners</span></div></footer></body></html>
"""


def main():
    for t in LANGS:
        out = ROOT / t["path"].strip("/") / "index.html" if t["path"] != "/" else ROOT / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(t), encoding="utf-8")
        name = "success.html" if t["lang"] == "de" else f"success-{t['lang']}.html"
        (ROOT / name).write_text(success(t), encoding="utf-8")
        lp = ROOT / t["legal_path"].lstrip("/")
        lp.write_text(legal(t), encoding="utf-8")
        print("written", out.relative_to(ROOT), name, lp.relative_to(ROOT))


if __name__ == "__main__":
    main()

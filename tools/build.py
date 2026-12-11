#!/usr/bin/env python3
"""Builds the Meisatsu Partners static site into ./site from page bodies below."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "site")
EMAIL = "js@meisatsupartners.com"
CREDIT = "the Studio at Meisatsu Partners · NapaSource · Napa, CA, USA"

NAV = [("index.html", "Home"), ("studio.html", "The Studio"), ("prets-allez.html", "Prêts ? Allez !"),
       ("cruvantage.html", "CruVantage"), ("press.html", "Press kit"), ("support.html", "Support"), ("privacy.html", "Privacy")]

def page(fname, title, desc, body, extra_css=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Website of Meisatsu Partners and its games studio, featuring the 3D fencing game Prêts ? Allez !. Pages for the studio, the game, a press kit, support and privacy. Deep navy club-heritage look with gold and crimson and a crest emblem.">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0c1730">
<link rel="icon" href="assets/meisatsu-mark.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;600&display=swap">
<link rel="stylesheet" href="assets/styles.css">
{('<style>' + extra_css + '</style>') if extra_css else ''}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/meisatsu-partners-logo-reversed.png" alt="Meisatsu Partners" width="196" height="28"></a>
<nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div><img src="assets/meisatsu-partners-logo-reversed.png" alt="Meisatsu Partners" width="210" height="30" style="margin-bottom:10px">Home of the Studio at Meisatsu Partners.</div>
<div><strong>Contact</strong><br><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div><strong>CruVantage</strong><br><a href="cruvantage.html">About CruVantage</a> · <a href="https://www.cruvantage.com">cruvantage.com</a></div>
<div><strong>Prêts ? Allez !</strong><br><a href="prets-allez.html">The game</a> · <a href="press.html">Press kit</a> · <a href="support.html">Support</a> · <a href="privacy.html">Privacy</a></div>
<div class="credit">{CREDIT}</div>
</div></footer>
</body>
</html>
"""

CREST = '<img src="assets/crest.svg" alt="Crest of the Studio at Meisatsu Partners: crossed blades on a navy shield" width="240" height="280">'

# ---------- piste scene (original drawing) ----------
PISTE = """<svg class="scene" viewBox="0 0 640 440" role="img" aria-label="Illustration: a lit fencing piste with Left and Right scoring lamps under the studio crest">
<defs>
<radialGradient id="glow" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#1f3a78"/><stop offset="1" stop-color="#0a1328"/></radialGradient>
<linearGradient id="strip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3d6b"/><stop offset="1" stop-color="#3b4f82"/></linearGradient>
</defs>
<rect width="640" height="440" fill="url(#glow)"/>
<g opacity=".35" stroke="#c9a646"><path d="M0 250 H640"/><path d="M0 256 H640" stroke-opacity=".5"/></g>
<path d="M250 250 H390 L600 440 H40 Z" fill="url(#strip)"/>
<g stroke="#e6cf86" stroke-width="2.5" fill="none">
<path d="M250 250 L40 440 M390 250 L600 440"/>
<path d="M320 250 V440" stroke-dasharray="10 10" stroke-opacity=".8"/>
<path d="M232 300 H408 M190 340 H450" stroke-opacity=".7"/>
</g>
<g>
<rect x="138" y="44" width="96" height="58" rx="10" fill="#140d14" stroke="#c9a646" stroke-width="2"/>
<rect x="150" y="56" width="72" height="34" rx="6" fill="#c8323f"/><text x="186" y="125" fill="#e6cf86" font-family="Inter,sans-serif" font-size="15" text-anchor="middle">Left</text>
<rect x="406" y="44" width="96" height="58" rx="10" fill="#0d1410" stroke="#c9a646" stroke-width="2"/>
<rect x="418" y="56" width="72" height="34" rx="6" fill="#2f9e5b"/><text x="454" y="125" fill="#e6cf86" font-family="Inter,sans-serif" font-size="15" text-anchor="middle">Right</text>
</g>
<image href="assets/crest.svg" x="270" y="40" width="100" height="117"/>
<text x="320" y="210" fill="#f3efe4" font-family="'Cormorant Garamond',Georgia,serif" font-size="42" font-weight="700" text-anchor="middle">Prêts ? Allez !</text>
</svg>"""

# ---------- HOME ----------
home_css = """
.hero{display:grid;gap:clamp(24px,4vw,56px);grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);align-items:center}
.hero .crest{justify-self:center;width:min(100%,300px)}
.feature{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:0;background:var(--panel);border:1px solid color-mix(in srgb,var(--gold) 40%,transparent);border-radius:14px;overflow:hidden}
.feature .txt{padding:clamp(22px,3vw,40px)}
.feature .scene{width:100%;height:100%;display:block;min-height:260px}
.feature .fg{width:100%;height:auto;display:block;align-self:center}
.tag{display:inline-block;color:var(--crim2);font-weight:600;font-size:14px;margin-bottom:8px}
.cv{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(20px,4vw,48px);align-items:center;background:#0a1b33;border:1px solid #10a7b5;border-radius:14px;padding:clamp(22px,3.5vw,44px)}
.cv .tag{color:#3cc6d3}
.cv .promise{font-family:"Cormorant Garamond",Georgia,serif;font-size:clamp(26px,3.4vw,36px);color:#f3efe4;line-height:1.15;margin:0 0 12px}
.cv .btn.teal{background:#0e8f9c;border-color:#0e8f9c;color:#fff}
.cv .btn.teal:hover{background:#10a7b5;border-color:#10a7b5}
@media(max-width:760px){.cv{grid-template-columns:1fr}}
@media(max-width:760px){.hero,.feature{grid-template-columns:1fr}.hero .crest{order:-1;width:170px}}
"""
home = f"""
<section class="band"><div class="wrap hero">
<div>
<h1>Games and apps, made in Napa.</h1>
<hr class="rule">
<p class="lead">Meisatsu Partners is the home of the Studio at Meisatsu Partners, where we design and build games and apps. Our first title is Prêts ? Allez !, a 3D fencing game.</p>
<div class="btns"><a class="btn primary" href="studio.html">Visit the Studio</a><a class="btn" href="mailto:{EMAIL}">Contact us</a></div>
</div>
<div class="crest"><img src="assets/meisatsu-mark-reversed.png" alt="Meisatsu Partners mark" width="300" height="300"></div>
</div></section>

<section class="band alt"><div class="wrap">
<div class="feature">
<div class="txt">
<span class="tag">From the Studio</span>
<h2>Prêts ? Allez !</h2>
<p>A 3D fencing game: foil, épée and sabre, with referee/director training modules for all three weapons.</p>
<p class="mute">Coming soon to Google Play and the App Store.</p>
<div class="btns"><a class="btn primary" href="prets-allez.html">See the game</a></div>
</div>
<img class="fg" src="assets/shots/feature-graphic.jpg" width="1024" height="500" alt="Prêts ? Allez ! feature graphic: Referee Training, all three weapons — foil, épée, sabre" loading="lazy">
</div>
</div></section>

<section class="band" id="cruvantage"><div class="wrap">
<div class="cv">
<div><img src="assets/cruvantage-logo-reversed.png" alt="CruVantage Winery Intelligence" width="1000" height="190" style="width:min(100%,460px)"></div>
<div>
<span class="tag">Also from Meisatsu Partners</span>
<p class="promise">Know where you stand. See what comes next.</p>
<p>CruVantage turns winery accounting and operating information into clearer costs, stronger forecasts and better decisions.</p>
<div class="btns"><a class="btn teal" href="cruvantage.html">Learn about CruVantage</a><a class="btn" href="https://www.cruvantage.com">Visit cruvantage.com</a></div>
</div>
</div>
</div></section>

<section class="band alt"><div class="wrap">
<h2>Get in touch</h2>
<p>Questions, press or partnerships: write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<div class="btns"><a class="btn primary" href="mailto:{EMAIL}">Email us</a></div>
</div></section>
"""

# ---------- STUDIO ----------
studio_css = """
.two{display:grid;gap:clamp(24px,4vw,56px);grid-template-columns:minmax(0,1fr) 260px;align-items:start}
.credit-box{border:1px solid var(--gold);border-radius:12px;padding:18px 20px;background:var(--panel);font-size:15px}
.feature-row{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(20px,3vw,40px);align-items:center}
.feature-row .scene{width:100%;border-radius:12px;border:1px solid color-mix(in srgb,var(--gold) 40%,transparent)}
@media(max-width:760px){.two,.feature-row{grid-template-columns:1fr}.two .crestcol{display:none}}
"""
studio = f"""
<section class="band"><div class="wrap two">
<div>
<h1>The Studio at Meisatsu Partners</h1>
<hr class="rule">
<p class="lead">We are a small studio in Napa, California, making games and apps.</p>
<p>We build carefully, test with real players, and keep our games free of ads and data collection.</p>
<div class="credit-box"><strong>Credits</strong><br>{CREDIT}</div>
</div>
<div class="crestcol">{CREST}</div>
</div></section>

<section class="band alt"><div class="wrap feature-row">
<img class="scene" src="assets/shots/title-1600.jpg" srcset="assets/shots/title-800.jpg 800w, assets/shots/title-1600.jpg 1600w" sizes="(max-width: 760px) 92vw, 600px" width="1600" height="736" alt="Prêts ? Allez ! title screen" loading="lazy">
<div>
<h2>First title: Prêts ? Allez !</h2>
<p>A 3D fencing game: foil, épée and sabre, with referee/director training modules for all three weapons.</p>
<p class="mute">Coming soon to Google Play and the App Store.</p>
<div class="btns"><a class="btn primary" href="prets-allez.html">See the game</a><a class="btn" href="press.html">Press kit</a></div>
</div>
</div></section>
"""

# ---------- SCREENSHOTS (from Jim's En Garde V4 folder) ----------
SHOTS = [
    ("title", "Title screen", "Prêts ? Allez ! title screen with the Referee Training Modules button and the language choices"),
    ("referee-training", "Referee training", "Referee training: the director picks the right call from four answers"),
    ("foil", "Foil bout", "A foil bout in a sunlit fencing hall, with the score and touch controls"),
    ("epee", "Épée bout", "An épée bout on a lit piste in a wood-panelled hall"),
    ("sabre", "Sabre bout", "A sabre bout with the referee between the two fencers"),
    ("video-review", "Video review", "Video review: the coach explains the action and the referee gives the call"),
    ("replay", "Slow-motion replay", "Slow-motion replay showing the right-of-way timeline and fencing distance"),
]
def shot_img(k, alt, sizes="(max-width: 760px) 92vw, 560px", eager=False):
    return (f'<img src="assets/shots/{k}-1600.jpg" srcset="assets/shots/{k}-800.jpg 800w, assets/shots/{k}-1600.jpg 1600w" '
            f'sizes="{sizes}" width="1600" height="736" alt="{alt}"{"" if eager else " loading=\"lazy\""} decoding="async">')

# ---------- GAME ----------
features = [
    ("Three weapons", "Foil, épée and sabre, each with authentic right-of-way rules."),
    ("Full competition", "Fence your way from the table of 32 to the final."),
    ("Online two-player", "Challenge a friend online: Left vs Right."),
    ("Nine languages", "English, French, Spanish, Italian, German, Russian, Mandarin, Japanese and Korean."),
    ("Referee calls", "Hear the referee's calls in French or English."),
    ("Left-handed options", "Fence left-handed, or face a left-handed opponent."),
    ("Grip and blade choices", "Choose your grip and blade in foil and épée."),
]
feat_html = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in features)
shot_html = "".join(f'<figure class="shot">{shot_img(k, alt)}<figcaption>{cap}</figcaption></figure>' for k, cap, alt in SHOTS)

game_css = """
.ghero{display:grid;gap:clamp(24px,4vw,56px);grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);align-items:center}
.ghero .scene{width:100%;border-radius:14px;border:1px solid color-mix(in srgb,var(--gold) 40%,transparent);box-shadow:0 24px 50px #0007}
.tagline{font-family:"Cormorant Garamond",Georgia,serif;font-size:26px;color:var(--crim2);font-weight:700;margin:0 0 10px}
.ref{display:grid;grid-template-columns:auto minmax(0,1fr);gap:22px;align-items:center;background:linear-gradient(120deg,#a3202c,#6e1220);color:#fff;border:2px solid var(--gold);border-radius:16px;padding:clamp(22px,3vw,36px);margin-bottom:22px}
.ref h2{color:#fff;margin:0 0 .3em;font-size:clamp(26px,3.6vw,38px)}
.ref p{margin:0;color:#f6e7e7}
.ref .whistle{width:74px;height:74px;border-radius:50%;border:2px solid var(--gold2);display:grid;place-items:center;font:700 30px/1 "Cormorant Garamond",serif;color:var(--gold2)}
.prices{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr))}
.price{background:var(--panel);border:1px solid color-mix(in srgb,var(--gold) 35%,transparent);border-radius:12px;padding:22px}
.price .amt{font:700 40px/1 "Cormorant Garamond",serif;color:var(--gold2);margin:4px 0 10px;white-space:nowrap}
.price p{margin:0;color:var(--mute)}
.gallery{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:10px}
.shot{flex:0 0 min(88%,560px);scroll-snap-align:start;margin:0}
.shot img{width:100%;height:auto;aspect-ratio:2868/1320;object-fit:cover;border-radius:12px;border:1px solid color-mix(in srgb,var(--gold) 40%,transparent);background:var(--panel)}
.shot figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.gnav{display:flex;gap:10px;margin-top:8px}
.gnav button{min-width:48px;min-height:44px;border-radius:8px;border:2px solid var(--gold);background:transparent;color:var(--ink);font-size:20px;cursor:pointer}
.where{display:grid;gap:10px;padding:0;margin:0;list-style:none}
.where li{background:var(--panel);border-radius:10px;padding:14px 18px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 16px;border:1px solid color-mix(in srgb,var(--gold) 25%,transparent)}
.where li span{color:var(--mute)}
.facts{display:flex;flex-wrap:wrap;gap:12px;margin-top:20px}
.facts div{border:1px solid var(--gold);border-radius:999px;padding:8px 16px;font-weight:600}
@media(max-width:760px){.ghero{grid-template-columns:1fr}.ref{grid-template-columns:1fr}.ref .whistle{display:none}}
"""
game = f"""
<section class="band"><div class="wrap ghero">
<div>
<h1>Prêts ? Allez !</h1>
<p class="lead">A 3D fencing game: foil, épée and sabre, with referee/director training modules for all three weapons.</p>
<div class="btns">
<span class="btn soon" aria-disabled="true">Google Play <small>Coming soon</small></span>
<span class="btn soon" aria-disabled="true">App Store <small>Coming soon</small></span>
</div>
</div>
<img class="scene" src="assets/shots/foil-1600.jpg" srcset="assets/shots/foil-800.jpg 800w, assets/shots/foil-1600.jpg 1600w" sizes="(max-width: 760px) 92vw, 600px" width="1600" height="736" alt="Prêts ? Allez ! gameplay: a foil bout in a sunlit fencing hall" decoding="async">
</div></section>

<section class="band alt" id="features"><div class="wrap">
<div class="ref">
<div class="whistle" aria-hidden="true">R</div>
<div><h2>REFEREE/DIRECTOR TRAINING MODULES FOR ALL WEAPONS</h2>
<p>Learn to call the action in foil, épée and sabre.</p></div>
</div>
<div class="grid">{feat_html}</div>
</div></section>

<section class="band" id="pricing"><div class="wrap">
<h2>Pricing</h2>
<hr class="rule">
<div class="prices">
<div class="price"><h3>Free to try</h3><div class="amt">$0</div><p>Play foil for free.</p></div>
<div class="price"><h3>Full game</h3><div class="amt">$5.99</div><p>One-time unlock of the full game.</p></div>
<div class="price"><h3>Two-player</h3><div class="amt">$3.99</div><p>Bought by the host only. Your friend joins free.</p></div>
</div>
</div></section>

<section class="band alt" id="media"><div class="wrap">
<h2>Gallery</h2>
<hr class="rule">
<div class="gallery" id="gal" tabindex="0" aria-label="Screenshots">{shot_html}</div>
<div class="gnav"><button type="button" id="prev" aria-label="Previous screenshot">‹</button><button type="button" id="next" aria-label="Next screenshot">›</button></div>
</div></section>

<section class="band" id="find"><div class="wrap">
<h2>Where to find it</h2>
<hr class="rule">
<ul class="where">
<li><strong>Google Play</strong><span>Coming soon</span></li>
<li><strong>App Store</strong><span>Coming soon</span></li>
<li><strong>Contact</strong><a href="mailto:{EMAIL}">{EMAIL}</a></li>
</ul>
<div class="facts"><div>Ages 9+</div><div>No data collected</div></div>
<p class="mute" style="margin-top:22px">Made by {CREDIT}.</p>
</div></section>
<script>{{const g=document.getElementById('gal');const step=()=>g.querySelector('.shot').getBoundingClientRect().width+14;
document.getElementById('prev').addEventListener('click',()=>g.scrollBy({{left:-step(),behavior:'smooth'}}));
document.getElementById('next').addEventListener('click',()=>g.scrollBy({{left:step(),behavior:'smooth'}}));
g.addEventListener('keydown',e=>{{if(e.key==='ArrowRight')g.scrollBy({{left:step()}});if(e.key==='ArrowLeft')g.scrollBy({{left:-step()}})}});}}</script>
"""

# ---------- CRUVANTAGE (copy from Jim's CruVantage brand sheet and homepage draft) ----------
CV_MODULES = [
    ("CAIT", "Cost Accounting Intelligence", "True bottle cost, with the TICE tax engine and audit-ready workpapers."),
    ("TICE", "Tax Intelligence", "Federal and California excise, filing-ready and reconciled."),
    ("WANDA", "Winery Durability Assessment", "Where you stand, scored across ten dimensions."),
    ("EVE", "Enterprise Value Engine", "A living 10-year model of what your winery is worth."),
    ("LUNA", "Lender Bridge", "Board- and lender-ready packages, interpreted and generated for you."),
    ("VOX", "Your Virtual Board of Directors", "Eight specialists that deliberate above every module."),
]
cv_mod_html = "".join(f'<div class="card cvm"><span class="code">{c}</span><h3>{n}</h3><p>{d}</p></div>' for c, n, d in CV_MODULES)
cv_who = ["Owners", "CEOs", "General Managers", "Controllers", "CFOs", "Boards", "Lenders", "Investors", "CPAs"]
cv_css = """
.cvhero{display:grid;gap:clamp(24px,4vw,56px);grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);align-items:center}
.cvhero .promise{font-family:"Cormorant Garamond",Georgia,serif;font-size:clamp(34px,5vw,54px);line-height:1.05;color:#f3efe4;margin:18px 0 14px;text-wrap:balance}
.cvhero .mark{justify-self:center;width:min(100%,260px)}
.teal-rule{height:2px;background:linear-gradient(90deg,#10a7b5,transparent);border:0;margin:0 0 22px;max-width:220px}
.cvm{border-color:#10a7b555}
.cvm .code{display:inline-block;font:600 13px/1 Inter,sans-serif;color:#0a1b33;background:#3cc6d3;border-radius:6px;padding:5px 8px;margin-bottom:10px}
.who{display:flex;flex-wrap:wrap;gap:10px;padding:0;margin:0;list-style:none}
.who li{border:1px solid #10a7b5;border-radius:999px;padding:8px 16px;font-weight:600}
.btn.teal{background:#0e8f9c;border-color:#0e8f9c;color:#fff}.btn.teal:hover{background:#10a7b5;border-color:#10a7b5}
.diff{font-family:"Cormorant Garamond",Georgia,serif;font-size:clamp(24px,3vw,32px);line-height:1.2;color:#f3efe4;max-width:30ch}
@media(max-width:760px){.cvhero{grid-template-columns:1fr}.cvhero .mark{order:-1;width:140px}}
"""
cruvantage = f"""
<section class="band"><div class="wrap cvhero">
<div>
<img src="assets/cruvantage-logo-reversed.png" alt="CruVantage Winery Intelligence" width="1000" height="190" style="width:min(100%,520px)">
<p class="promise">Know where you stand. See what comes next.</p>
<p class="lead">CruVantage turns winery accounting and operating information into clearer costs, stronger forecasts and better decisions.</p>
<div class="btns"><a class="btn teal" href="https://www.cruvantage.com">Visit cruvantage.com</a><a class="btn" href="mailto:{EMAIL}?subject=CruVantage">Ask about CruVantage</a></div>
</div>
<img class="mark" src="assets/cruvantage-mark-reversed.png" alt="" width="294" height="294">
</div></section>

<section class="band alt"><div class="wrap">
<p class="diff">Accounting software records what happened. CruVantage helps you understand why — and what happens next.</p>
</div></section>

<section class="band"><div class="wrap">
<h2>The CruVantage Suite</h2>
<hr class="teal-rule">
<p>Six connected products. One source of truth.</p>
<div class="grid">{cv_mod_html}</div>
</div></section>

<section class="band alt"><div class="wrap">
<h2>Who it's for</h2>
<hr class="teal-rule">
<ul class="who">{"".join(f"<li>{w}</li>" for w in cv_who)}</ul>
</div></section>

<section class="band"><div class="wrap">
<h2>Built from experience</h2>
<hr class="teal-rule">
<p class="lead">CruVantage is a winery-intelligence platform developed by Meisatsu, founded by wine-industry and financial professionals Jim Silver and Chris McDonald. It was built inside the wine industry, not adapted from another one.</p>
<div class="btns"><a class="btn teal" href="https://www.cruvantage.com">Visit cruvantage.com</a></div>
</div></section>
"""

# ---------- PRESS ----------
D25 = "Prêts ? Allez ! is a 3D fencing game: foil, épée and sabre with authentic right-of-way rules, plus referee/director training modules for all three weapons."
D100 = ("Prêts ? Allez ! is a 3D fencing game for phones from the Studio at Meisatsu Partners in Napa, California. "
        "Players fence foil, épée and sabre under authentic right-of-way rules, then take the director's role with "
        "referee/director training modules for all three weapons. A full competition runs from the table of 32 to the final, "
        "plus online two-player bouts. The game speaks nine languages, with referee calls in French or English, "
        "and offers left-handed play and grip and blade choices. It is free to try with foil, and the full game unlocks for $5.99. "
        "Ages 9+. No data collected.")
press_css = """
.kit{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr))}
.kit .card p{color:var(--ink)}
.copy{margin-top:12px;min-height:44px;padding:8px 16px;border-radius:8px;border:2px solid var(--gold);background:transparent;color:var(--ink);font:600 15px Inter,sans-serif;cursor:pointer}
.logo{display:flex;gap:20px;align-items:center;flex-wrap:wrap}
.logo img{width:120px}
.wc{font-size:13px;color:var(--mute)}
.slots{display:grid;gap:18px;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr))}
.slots figure{margin:0}.slots img{width:100%;height:auto;border-radius:10px;border:1px solid color-mix(in srgb,var(--gold) 35%,transparent)}
.slots figcaption{font-size:14px;color:var(--mute);margin-top:6px}
"""
slots = "".join(f'<figure>{shot_img(k, alt, sizes="(max-width: 600px) 92vw, 380px")}<figcaption>{cap} · <a href="assets/shots/{k}-full.jpg">full size</a></figcaption></figure>' for k, cap, alt in SHOTS)
press = f"""
<section class="band"><div class="wrap">
<h1>Press kit</h1>
<hr class="rule">
<p class="lead">Everything you need to write about Prêts ? Allez !. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>
<section class="band alt"><div class="wrap kit">
<div class="card"><h3>Short description <span class="wc">(25 words)</span></h3><p id="d25">{D25}</p><button class="copy" data-t="d25" type="button">Copy</button></div>
<div class="card"><h3>Long description <span class="wc">(about 100 words)</span></h3><p id="d100">{D100}</p><button class="copy" data-t="d100" type="button">Copy</button></div>
<div class="card"><h3>Meisatsu Partners logo</h3><div class="logo" style="flex-direction:column;align-items:flex-start"><img src="assets/meisatsu-partners-logo-reversed.png" alt="Meisatsu Partners logo" style="width:min(100%,280px)"><p><a href="assets/meisatsu-partners-logo.png">Logo, navy (PNG)</a> · <a href="assets/meisatsu-partners-logo-reversed.png">Logo, white (PNG)</a> · <a href="assets/meisatsu-mark.png">Mark only (PNG)</a></p></div></div>
<div class="card"><h3>Studio crest</h3><div class="logo"><img src="assets/crest.svg" alt="Studio crest"><p><a href="assets/crest.svg">Crest (SVG)</a></p></div></div>
<div class="card"><h3>Game icon and feature graphic</h3><div class="logo"><img src="assets/shots/game-icon.png" alt="Prêts ? Allez ! game icon" style="width:96px;border-radius:18px"><p><a href="assets/shots/game-icon.png">Game icon (PNG, 512 px)</a><br><a href="assets/shots/feature-graphic.jpg">Feature graphic (1024 × 500)</a></p></div></div>
<div class="card"><h3>Facts</h3><p>Developer: {CREDIT}<br>Platforms: Google Play and App Store (coming soon)<br>Price: free to try; full game $5.99; two-player $3.99<br>Languages: 9<br>Ages 9+. No data collected.</p></div>
</div></section>
<section class="band"><div class="wrap">
<h2>Screenshots</h2>
<p class="mute">Seven screenshots from the game, 2868 × 1320. Click "full size" to download.</p>
<div class="slots">{slots}</div>
</div></section>
<script>{{for(const b of document.querySelectorAll('.copy'))b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById(b.dataset.t).textContent);b.textContent='Copied'}}catch(e){{b.textContent='Select the text to copy'}}}});}}</script>
"""

# ---------- SUPPORT ----------
faq = [
    ("How do I restore my purchases?", "Open the purchase screen in the game and tap Restore Purchases. It appears on both the full-game and two-player purchase boxes."),
    ("Which languages does the game support?", "English, French, Spanish, Italian, German, Russian, Mandarin, Japanese and Korean. Referee calls can be in French or English."),
    ("Which devices can I play on?", "Prêts ? Allez ! is coming soon to Android phones through Google Play and to iPhone through the App Store."),
    ("Does my friend need to buy two-player?", "No. Only the host buys the two-player unlock; the friend joins free."),
]
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
support_css = """
details{background:var(--panel);border:1px solid color-mix(in srgb,var(--gold) 30%,transparent);border-radius:10px;margin-bottom:10px}
summary{cursor:pointer;padding:16px 18px;font-weight:600;min-height:44px}
details p{padding:0 18px 16px;margin:0;color:var(--mute)}
"""
support = f"""
<section class="band"><div class="wrap">
<h1>Support</h1>
<hr class="rule">
<p class="lead">Need help with Prêts ? Allez !? Email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will get back to you.</p>
<div class="btns"><a class="btn primary" href="mailto:{EMAIL}">Email support</a></div>
</div></section>
<section class="band alt"><div class="wrap">
<h2>Questions</h2>
{faq_html}
</div></section>
"""

# ---------- PRIVACY (Jim's existing text, copied unchanged) ----------
privacy_css = """
.policy{max-width:760px;background:#fbf8f1;color:#1d2433;border-top:6px solid var(--gold);border-radius:4px;padding:clamp(22px,4vw,40px);margin:0 auto;font:17px/1.65 Georgia,"Times New Roman",serif}
.policy h1{color:#0f1b33;font-size:clamp(30px,4.5vw,40px)}
.policy h2{color:#8c1c24;font-size:22px;margin-top:1.3em}
.policy a{color:#8c1c24}
.policy .date{color:#666}
"""
privacy = f"""
<section class="band"><article class="policy">
<h1>Prêts ? Allez ! — Privacy Policy</h1>
<p class="date">Effective 28 November 2026</p>
<p>Prêts ? Allez ! is a fencing game made by James Silver (the Studio at Meisatsu Partners, NapaSource, Napa, California, USA). This policy explains how the game handles your information. In short: <strong>we do not collect, store, sell or share your personal information.</strong></p>
<h2>Information we do not collect</h2>
<p>The game has no user accounts, no advertising, no analytics and no tracking. It does not ask for or collect your name, email address, location, contacts, photos, microphone, camera or device identifiers.</p>
<h2>Information kept on your device</h2>
<p>Your settings (language, voices, controls), the player name you type, and your game progress and results are saved only on your own device so the game can remember them. They are not sent to us. Uninstalling the game or clearing its data deletes them.</p>
<h2>Purchases</h2>
<p>In-app purchases (such as the full-game and two-player unlocks) are handled entirely by Google Play or the Apple App Store under their own privacy policies. We never see or receive your payment details; the store only tells the game that an unlock was purchased.</p>
<h2>Online two-player games</h2>
<p>If you play an online two-player game, the game sends your moves and the player name you chose to your opponent through our relay server, only while the bout is in progress. The relay passes this information on in real time and does not store it, and we do not use it for any other purpose. Like any web server, the hosting service may briefly handle your device's IP address to deliver the connection.</p>
<h2>Children</h2>
<p>The game is suitable for players aged 9 and over. Because we do not collect personal information from anyone, we do not knowingly collect personal information from children.</p>
<h2>Changes to this policy</h2>
<p>If this policy changes, the updated version will be posted on this page with a new effective date.</p>
<h2>Contact</h2>
<p>Questions about this policy: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</article></section>
"""

PAGES = [
    ("index.html", "Meisatsu Partners", "Meisatsu Partners, home of the Studio at Meisatsu Partners in Napa, California.", home, home_css),
    ("studio.html", "The Studio at Meisatsu Partners", "The Studio at Meisatsu Partners makes games and apps in Napa, California.", studio, studio_css),
    ("prets-allez.html", "Prêts ? Allez ! — 3D fencing game", "A 3D fencing game: foil, épée and sabre, with referee/director training modules for all three weapons.", game, game_css),
    ("cruvantage.html", "CruVantage — Winery Intelligence", "CruVantage turns winery accounting and operating information into clearer costs, stronger forecasts and better decisions.", cruvantage, cv_css),
    ("press.html", "Press kit — Prêts ? Allez !", "Press kit for Prêts ? Allez !: descriptions, crest, screenshots and contact.", press, press_css),
    ("support.html", "Support — Prêts ? Allez !", "Support and frequently asked questions for Prêts ? Allez !.", support, support_css),
    ("privacy.html", "Privacy Policy — Prêts ? Allez !", "Privacy policy for Prêts ? Allez !.", privacy, privacy_css),
]
for fname, title, desc, body, css in PAGES:
    (OUT / fname).write_text(page(fname, title, desc, body, css), encoding="utf-8")
print("built", len(PAGES), "pages into", OUT)
print("D25 words:", len(D25.split()), "| D100 words:", len(D100.split()))

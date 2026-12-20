#!/usr/bin/env python3
"""Generate the static pages from tools/content.py.

    python3 tools/build.py

Writes index.html, about/, contact/, projects/, projects/<slug>/ and 404.html
at the repository root. No dependencies are required; if Pillow is installed,
image width/height attributes are added to prevent layout shift.
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import content as C  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "img")
VERSION = "20261220"

try:
    from PIL import Image
except ImportError:  # optional
    Image = None

e = html.escape
PROJ = {p["slug"]: p for p in C.PROJECTS}


def img(name, alt="", cls="", eager=False, sizes=None):
    src = f"/assets/img/{name}.webp"
    dims = ""
    if Image:
        try:
            with Image.open(os.path.join(IMG, name + ".webp")) as im:
                dims = f' width="{im.width}" height="{im.height}"'
        except OSError:
            pass
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="{src}" alt="{e(alt)}"{dims}{c}{load}>'


def mlink(label, href, ext=False, cls="mlink"):
    t = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="{cls}" href="{e(href)}"{t}><span>{e(label)}</span><span aria-hidden="true">{e(label)}</span></a>'


ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'


def head(title, desc, path, image="card-insomnia"):
    url = C.SITE["url"] + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C.SITE['url']}/assets/img/{image}.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link rel="preload" href="/assets/fonts/neutral-sans-variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chivo+Mono:wght@300;400&family=Inter:opsz,wght@14..32,500..700&family=Schibsted+Grotesk:wght@500;700&display=swap">
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=switzer@400,500,600,700&display=swap">
<link rel="stylesheet" href="/assets/css/site.css?v={VERSION}">
<script>document.documentElement.classList.add('js')</script>
<script src="/assets/js/site.js?v={VERSION}" defer></script>
</head>
<body>
"""


def nav(intro=False):
    links = "".join(mlink(t, h) for t, h in [("Projects", "/projects/"), ("About", "/about/"), ("Contact", "/contact/")])
    social = "".join(f'<a href="{u}" target="_blank" rel="noopener" data-stagger style="--i:{5 + i}">{e(m)}</a>' for i, (_, m, u) in enumerate(C.SOCIAL))
    main = "".join(f'<a href="{h}" data-stagger style="--i:{i}">{t}</a>' for i, (t, h) in enumerate([("Home", "/"), ("Projects", "/projects/"), ("About", "/about/"), ("Contact", "/contact/")]))
    return f"""<header class="nav{' nav--intro' if intro else ''}">
  <div class="nav__bar">
    <a class="logo" href="/" aria-label="Sriraj — home">Sriraj.®</a>
    <nav class="nav__links" aria-label="Main">{links}</nav>
    <button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
  </div>
</header>
<div class="menu" id="menu">
  <nav class="menu__main" aria-label="Mobile">{main}</nav>
  <div class="menu__social">{social}</div>
  <div class="menu__contact">
    <a href="mailto:{C.SITE['email']}" data-stagger style="--i:9">{C.SITE['email']}</a>
    <a href="{e(C.SITE['resume'])}" target="_blank" rel="noopener" data-stagger style="--i:10">Download Resume</a>
  </div>
</div>
"""


def cta():
    return f"""<section class="cta" aria-label="Contact">
  <div class="cta__photo">{img('cta-portrait', 'Portrait of Sriraj Rajkumar')}</div>
  <a class="cta__text" href="/contact/" data-appear><span>Let's </span><span>work </span><span>together</span></a>
  <div class="pill" aria-hidden="true">Get in touch {ARROW}</div>
</section>
"""


def footer():
    links = "".join(mlink(t, h) for t, h in [("About", "/about/"), ("Projects", "/projects/"), ("Contact", "/contact/")])
    social = "".join(mlink(s, u, ext=True) for s, _, u in C.SOCIAL)
    return f"""<footer class="footer">
  <div class="footer__inner">
    <div class="footer__brand">
      <a class="logo" href="/">Sriraj.®</a>
      <p class="footer__copy body-s">{e(C.SITE['copyright'])}</p>
    </div>
    <div class="footer__right">
      <nav class="footer__links" aria-label="Footer">{links}</nav>
      <div class="footer__social">{social}</div>
    </div>
  </div>
</footer>
</body>
</html>
"""


def card(slug, title, year, image, alt_image=None, delay=0):
    p = PROJ[slug]
    alt = f'<img src="/assets/img/{alt_image}.webp" alt="" class="alt" loading="lazy" decoding="async">' if alt_image else ""
    return f"""<a class="card{' has-alt' if alt_image else ''}" href="/projects/{slug}/" data-appear style="--delay:{delay}s">
  <div class="card__media">{img(image, p['title'] + ' — ' + p['slogan'], 'zoom')}{alt}</div>
  <div class="card__meta"><span class="card__title">{e(title)}</span><span class="card__year">{e(year)}</span></div>
</a>"""


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", path)


# ---------------------------------------------------------------- home
def home():
    H = C.HOME
    cards = "\n".join(card(s, t, y, i, a, (k % 3) * 0.08) for k, (s, t, y, i, a) in enumerate(C.HOME_CARDS))
    svcs = "\n".join(f"""<div class="svc">
  <button class="svc__btn" type="button" aria-expanded="false" aria-controls="svc-{k}">
    <span class="svc__num">{k + 1:02d}</span><span class="svc__title">{e(t)}</span><span class="svc__plus" aria-hidden="true"></span>
  </button>
  <div class="svc__panel" id="svc-{k}" role="region"><div><p class="body-m">{e(d)}</p></div></div>
</div>""" for k, (t, d) in enumerate(C.SERVICES))
    cursor = "".join(f'<img src="/assets/img/cursor-{k}.webp" alt="" loading="lazy">' for k in range(1, 6))
    body = f"""{nav(intro=True)}
<main>
<section class="hero" aria-label="Introduction">
  <div class="hero__photo">{img('hero-portrait', 'Sriraj Rajkumar smiling with arms open in a snowy forest', eager=True)}</div>
  <h1 class="hero__name"><span>{H['first']}</span><span>{H['last']}</span></h1>
  <div class="hero__about body-s">{''.join(f'<p>{e(l)}</p>' for l in H['lines'])}</div>
  <div class="hero__tags label">{''.join(f'<span>{e(t)}</span>' for t in H['tags'])}</div>
</section>

<section class="section intro" aria-label="Intro">
  <div class="wrap">
    <p class="label" data-appear>[Intro]</p>
    <p class="reveal-text">{e(H['intro'])}</p>
    <a class="btn-link" href="/about/" data-appear="sm">More about me</a>
  </div>
</section>

<section class="section" aria-labelledby="cases-title" style="padding-top:0">
  <div class="wrap">
    <div class="section-head">
      <h2 class="h1" id="cases-title" data-appear>Selected cases</h2>
      <a class="btn-link" href="/projects/" data-appear="sm">All Projects</a>
    </div>
    <div class="cards">
{cards}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="expertise-title">
  <div class="wrap split">
    <div class="head sticky">
      <p class="label" data-appear>Expertise</p>
      <h2 class="h1" id="expertise-title" data-appear>What I do.</h2>
    </div>
    <div class="services" data-appear>
{svcs}
    </div>
  </div>
  <div class="cursor-img" aria-hidden="true"><div class="cursor-img__track">{cursor}</div></div>
</section>
{cta()}</main>
"""
    write("index.html", head(C.SITE["title"], C.SITE["description"], "/", "hero-portrait") + body + footer())


# ---------------------------------------------------------------- about
def about():
    A = C.ABOUT
    jobs = "\n".join(f"""<div class="job" data-appear>
  <p class="job__year">{e(y)}</p>
  <div class="job__body"><p class="job__co">{e(co)}</p><p class="job__role body-m">{e(r)}</p></div>
</div>""" for y, co, r in C.JOBS)
    stats = "\n".join(f"""<div class="stat" data-appear>
  <p class="stat__num" data-count="{n}" data-prefix="{e(p)}" data-suffix="{e(s)}">{e(p)}{n}{e(s)}</p>
  <p class="stat__label body-l">{e(l)}</p>
</div>""" for n, p, s, l in C.STATS)
    hobbies = "\n".join(f"""<div class="hobby-row">
  <div class="hobby" data-appear>
    <div class="hobby__img">{img(i, t)}</div>
    <div class="hobby__text">
      <div><p class="hobby__num">{k + 1:02d}</p><h3 class="hobby__title">{e(t)}</h3></div>
      <p class="body-m">{e(d)}</p>
    </div>
  </div>
</div>""" for k, (t, i, d) in enumerate(C.HOBBIES))
    edu = "\n".join(f"""<div class="degree" data-appear>
  <p class="degree__date">{e(dt)}</p>
  <div class="degree__row"><p class="degree__name">{e(n)}</p><p class="body-m">{e(s)}</p></div>
</div>""" for dt, n, s in C.EDUCATION)
    body = f"""{nav()}
<main>
<section class="about-hero" aria-label="About me">
  <div class="wrap">
    <div class="about-hero__photo" data-appear>{img('about-portrait', 'Sriraj Rajkumar in a snowy forest', eager=True)}</div>
    <div class="about-hero__text">
      <h1 class="label" data-appear>About me</h1>
      {''.join(f'<p class="statement" data-appear>{e(p)}</p>' for p in A['paragraphs'])}
      <p class="body-l" data-appear>Currently open to product&nbsp;design roles in XR and beyond.</p>
    </div>
  </div>
</section>

<section class="section journey" aria-labelledby="journey-title">
  <div class="wrap">
    <div class="head sticky">
      <p class="label" data-appear>Experience</p>
      <h2 class="h1" id="journey-title" data-appear>My journey</h2>
    </div>
    <div class="journey__list">
{jobs}
    </div>
  </div>
</section>

<section class="stats" aria-label="Career impact">
  <div class="wrap">
{stats}
  </div>
</section>

<section class="section hobbies" aria-labelledby="hobbies-title">
  <div class="wrap">
    <div class="head sticky">
      <p class="label" data-appear>Off the clock</p>
      <h2 class="h1" id="hobbies-title" data-appear>Away from the work edition</h2>
    </div>
    <div class="hobbies__list">
{hobbies}
    </div>
  </div>
</section>

<section class="edu" aria-labelledby="edu-title">
  <div class="wrap">
    <div class="head">
      <p class="label" data-appear>Education</p>
      <h2 class="h1" id="edu-title" data-appear>My<br>Foundations</h2>
    </div>
    <div class="edu__list">
{edu}
    </div>
  </div>
</section>
{cta()}</main>
"""
    write("about/index.html", head("About — Sriraj Rajkumar", "Product designer specialising in XR, based in the USA. Experience, education and life away from work.", "/about/", "about-portrait") + body + footer())


# ---------------------------------------------------------------- projects list
def projects():
    cards = "\n".join(card(p["slug"], p["title"], p["year"], p["images"][0], None, (k % 2) * 0.08) for k, p in enumerate(C.PROJECTS))
    body = f"""{nav()}
<main>
<section class="page-top">
  <div class="wrap">
    <h1 class="display" data-appear>Projects.</h1>
    <p class="body-m" data-appear>{e(C.PROJECTS_INTRO)}</p>
  </div>
</section>
<section class="grid-2" aria-label="All projects">
  <div class="wrap"><div class="cards">
{cards}
  </div></div>
</section>
{cta()}</main>
"""
    write("projects/index.html", head("Projects — Sriraj Rajkumar", "Selected XR, AR, VR and product design work by Sriraj Rajkumar.", "/projects/") + body + footer())


# ---------------------------------------------------------------- project detail
def project(k, p):
    meta = [("Client", p["client"]), ("Year", p["year"]), ("Industry", p["industry"]), ("Turnaround time", p["turnaround"])]
    meta_html = "".join(f"<div><dt>{t}</dt><dd>{e(v)}</dd></div>" for t, v in meta if v)
    hero, wide, a, b = p["images"]
    imgs = f'<div class="pd__img pd__img--hero" data-appear>{img(hero, p["title"], eager=True)}</div>'
    after = ""
    if wide:
        after += f'<div class="pd__img pd__img--wide" data-appear>{img(wide, p["title"] + " — detail")}</div>'
    if a and b:
        after += f'<div class="pd__pair"><div class="pd__img" data-appear>{img(a, p["title"] + " — detail")}</div><div class="pd__img" data-appear style="--delay:.08s">{img(b, p["title"] + " — detail")}</div></div>'
    others = [C.PROJECTS[(k + i) % len(C.PROJECTS)] for i in range(1, 4)]
    more = "\n".join(card(o["slug"], o["title"], o["year"], o["images"][0], None, i * 0.08) for i, o in enumerate(others))
    body = f"""{nav()}
<main>
<article class="pd">
  <div class="wrap">
    <header class="pd__head">
      <div class="pd__intro">
        <h1 class="display" data-appear>{e(p['title'])}</h1>
        <p class="pd__slogan" data-appear>{e(p['slogan'])}</p>
        <p class="pd__overview body-s" data-appear>{p['overview']}</p>
      </div>
      <dl class="pd__meta body-s" data-appear>{meta_html}</dl>
    </header>
    {imgs}
    <div class="pd__body body-s" data-appear>{p['body']}</div>
    {after}
  </div>
</article>
<section class="more" aria-labelledby="more-title">
  <div class="wrap">
    <div class="head">
      <p class="label" data-appear>Other projects — 03</p>
      <h2 class="h1" id="more-title" data-appear>More projects</h2>
    </div>
    <div class="cards">
{more}
    </div>
  </div>
</section>
{cta()}</main>
"""
    desc = f"{p['title']} — {p['slogan']}. {html.unescape(p['overview'])}"[:300]
    write(f"projects/{p['slug']}/index.html", head(f"{p['title']} — Sriraj Rajkumar", desc, f"/projects/{p['slug']}/", hero) + body + footer())


# ---------------------------------------------------------------- contact
def contact():
    opts = "".join(f"<option>{e(o)}</option>" for o in C.PROJECT_TYPES)
    social = "".join(mlink(s, u, ext=True) for s, _, u in C.SOCIAL)
    body = f"""{nav()}
<main>
<section class="contact">
  <div class="wrap">
    <h1 class="sr-only">Contact</h1>
    <form class="form" data-to="{C.SITE['email']}" novalidate data-appear>
      <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" placeholder="John Doe" autocomplete="name" required></div>
      <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" placeholder="johndoe@email.com" autocomplete="email" required></div>
      <div class="field"><label for="f-type">Project Type</label><select id="f-type" name="type" required><option value="" disabled selected>Select…</option>{opts}</select></div>
      <div class="field"><label for="f-msg">Tell me about your project</label><textarea id="f-msg" name="message" placeholder="A brief description of what you're working on and what you're looking for." required></textarea></div>
      <button class="form__submit btn-link" type="submit">Submit</button>
      <p class="form__note" aria-live="polite"></p>
    </form>
    <div class="details">
      <div class="details__item" data-appear><p class="label">Email</p><a class="big-link" href="mailto:{C.SITE['email']}">{C.SITE['email']}</a></div>
      <div class="details__item" data-appear><p class="label">Resume</p><a class="big-link" href="{e(C.SITE['resume'])}" target="_blank" rel="noopener">Download Resume</a></div>
      <div class="details__item" data-appear><p class="label">Social</p><div class="row">{social}</div></div>
      <p class="h1" data-appear>Let's build<br>something lasting.</p>
    </div>
  </div>
</section>
</main>
"""
    write("contact/index.html", head("Contact — Sriraj Rajkumar", "Get in touch with Sriraj Rajkumar about product design roles in XR and beyond.", "/contact/") + body + footer())


# ---------------------------------------------------------------- 404
def not_found():
    body = f"""{nav()}
<main class="nf">
  <h1><span class="nf__code" style="display:block">404</span><span class="display" style="display:block">Page not found</span></h1>
  <a class="btn-link" href="/">Back Home</a>
</main>
"""
    write("404.html", head("Page not found — Sriraj Rajkumar", "This page doesn't exist.", "/404.html") + body + footer())


def sitemap():
    paths = ["/", "/projects/", "/about/", "/contact/"] + [f"/projects/{p['slug']}/" for p in C.PROJECTS]
    urls = "".join(f"<url><loc>{C.SITE['url']}{x}</loc></url>" for x in paths)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {C.SITE['url']}/sitemap.xml\n")


if __name__ == "__main__":
    sitemap()
    home()
    about()
    projects()
    for i, p in enumerate(C.PROJECTS):
        project(i, p)
    contact()
    not_found()

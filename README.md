# srirajportfolio.com

Portfolio of Sriraj Rajkumar, a product designer specialising in XR.
It's a static site (plain HTML, CSS and JS) recreated from the Framer design and hosted on GitHub Pages at
**https://srirajportfolio.com**.

```
index.html                     Home
about/index.html               About
projects/index.html            Projects list
projects/<project>/index.html  One page per project
contact/index.html             Contact
404.html                       Not-found page
assets/css/site.css            All styles (desktop ≥1200px, tablet 810–1199px, phone <810px)
assets/js/site.js              Interactions (nav, menu, scroll reveals, accordion, cursor effects, counters, form)
assets/img/                    Images (WebP)
assets/fonts/                  Neutral Sans (hero name); other fonts load from Google Fonts and Fontshare
tools/content.py               ALL text and image choices live here
tools/build.py                 Regenerates the HTML pages from content.py
CNAME / .nojekyll              GitHub Pages settings, so leave them as they are
```

## Changing content

1. Edit the text in **`tools/content.py`**: projects, experience, stats, hobbies, education, links and so on.
2. Rebuild the pages:
   ```bash
   python3 tools/build.py
   ```
3. Commit the changed files and push. GitHub Pages republishes in a minute or two.

To change an image, put a `.webp` file in `assets/img/` and reference its name (without `.webp`) in `content.py`.
Images about 1400–2000px wide look sharp and stay small.

You can also edit the generated `.html` files directly for a one-off fix, but the next run of `build.py` overwrites those edits.

## Previewing locally

```bash
python3 -m http.server 8000
```
Then open http://localhost:8000. Use a local server rather than opening the file directly, because the pages use root paths such as `/assets/...`.

## Notes

- **Contact form:** GitHub Pages can't receive form submissions, so the form opens the visitor's email app with the message filled in.
  To receive submissions directly, point the form at a service such as Formspree.
- **Neutral Sans** (the large hero name) is self-hosted from the Framer project. Check that its licence allows self-hosting.
  Every other font (Switzer, Schibsted Grotesk, Chivo Mono, Inter) is free to use and loads from Google Fonts or Fontshare.
- Animations honour the visitor's "reduce motion" setting.

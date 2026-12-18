# Securicor Ethiopia: website redesign

Brand and website redesign concept for Securicor Ethiopia P.L.C (securicorethiopia.com), by Edomias Yared.

## What's in this repo

| Folder | What it is |
|---|---|
| `cinematic-home/` | The cinematic, scroll-driven home page. It is plain HTML, CSS and JavaScript with no build step: open `index.html` directly or serve the folder from any static host. Also contains `BRIEF.md`, `STORYBOARD.md` and `TEST_REPORT.md`. |
| `design-canvas/project/` | Source of the five-page design canvas (Home, About, Services, Founders, Contact) as `.dc.html` artboards, plus `canvas.json`. |
| `assets/` | Source images: company photos, client logos and the shield logo. |

### Running the cinematic home page
```
cd cinematic-home
python3 -m http.server 8000
# then open http://localhost:8000
```
The page loads the Archivo typeface from Google Fonts. Everything else (images, logos, scripts) is self-contained in the folder.

### About the design canvas files
The `.dc.html` files are the source of the five-page design canvas built in Claude Design. They need the Claude Design runtime to render, so they won't open as ordinary web pages. Images inside them point to hosted asset URLs (`/_blob/...`); local copies of most of those images are in `assets/`. To ship the five pages as a production site, port them to static HTML or to a framework, using these files as the reference.

### The static website (`website/`)
`website/` is the five-page canvas built as plain static pages; Vercel serves it. Rebuild it after any change to `design-canvas/project/`:
```
pip install playwright && python3 -m playwright install chromium
python3 tools/build-website.py
```

### Performance
The pages are built for a fast first visit on a phone: the Archivo font is served from `website/fonts/` and preloaded (no Google Fonts connections), photos load lazily with an 800px copy for smaller screens, the header logo uses a small file, and endless decorative animations pause when their section is off screen. Background textures are still on purpose: animating them repainted whole sections every frame. `vercel.json` sets long cache lifetimes for fonts, `site.js` (versioned by the build) and images.

### QA checks
Serve the site with `python3 -m http.server 4600 -d website`, then:
```
npm i axe-core
python3 tools/qa/audit.py http://localhost:4600     # errors, 404s, overflow, images, text, axe, at 10 widths
python3 tools/qa/interact2.py http://localhost:4600 # menu, tabs, contact form, keyboard focus
python3 tools/qa/keys.py http://localhost:4600      # tab arrow keys, skip link, landmarks, touch areas
```
A clean `audit.py` run prints nothing.

## Brand system
- **Colours:** navy `#0D1238`, Securicor blue `#1E2A8C`, red `#D42A2F`, white
- **Type:** Archivo variable (wide 125 for display, normal width for body)

## Before going live
- Confirm the licence for every non-company photo. `assets/photos/cctv-camera.webp` and `assets/photos/security-shoulder-patch.webp` appear to be third-party stock or from another company's site.
- Client logos are the property of their owners. Use them only with Securicor's clients' permission.
- The founder portrait and career details still need to be supplied.
- The contact form opens the visitor's email app (`mailto:`). It has no server behind it.

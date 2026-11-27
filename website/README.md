# MHN International Route — website

Static site, 78 files: 29 English pages, 28 Arabic pages (right-to-left, under `ar/`), a 404 page,
shared `assets/site.css` and `assets/site.js`. No build step and no server code. Internal links
were checked: none broken.

**Do not publish before Gate 5 (15 Mar 2027).** The site describes services that are not yet
cleared to sell.

## Preview locally

```bash
cd website && python3 -m http.server 8000
# open http://localhost:8000
```

## Before publishing (task W3) — every box must be ticked

- [ ] Gate 4 passed: `privacy-policy.html`, `terms.html` and their Arabic versions match the
      lawyer-approved text (`../legal/05`, `../legal/06`)
- [ ] Legal opinion applied: if visa-only help needs a MOTAC licence, remove offer B from
      `services.html`, `destinations.html`, every `*-visa.html` page and the home page, in both languages
- [ ] Only signed institutions are named as partners anywhere
- [ ] Founder name, story and city confirmed (task F1) on `about.html` and `ar/about.html`
- [ ] Brand colours confirmed from the logo file (task M2); update `assets/site.css` tokens
- [ ] Domain registered (task W1); it is currently written as `www.mhninternationalroute.com`
      in canonical, hreflang and Open Graph tags — replace across all pages if different
- [ ] Business email replaces the Gmail address if one is set up
- [ ] Analytics: replace `G-XXXXXXXXXX` with the real Google Analytics ID (57 pages). Until then
      `site.js` loads no analytics at all, even if a visitor accepts cookies
- [ ] Contact form tested on phone and desktop in both languages (it prepares a WhatsApp or email
      message; nothing is stored on a server)

## Hosting

Any free static host works. Two simple options:

- **GitHub Pages:** repository Settings → Pages → deploy from branch, folder `/website`
  (or move the files to `/docs`).
- **Vercel:** import the repository, set the root directory to `website`, framework "Other",
  no build command.

Point the registered domain at the host and turn on HTTPS.

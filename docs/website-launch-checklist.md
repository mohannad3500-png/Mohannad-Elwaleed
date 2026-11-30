# MHN International Route — website

Static site, 84 files: 32 English pages, 31 Arabic pages (right-to-left, under `ar/`), a 404 page,
shared `assets/site.css` and `assets/site.js`. No build step and no server code. Internal links
were checked: none broken.

**Nothing is published before Gate 3 (12 Jan 2027).** The site describes services that are not
yet cleared to sell.

## Soft launch at Gate 3 — only these pages

`index.html`, `about.html`, `study-in-malaysia.html`, `contact.html`, `privacy-policy.html`,
`terms.html`, `verify-us.html` and their `ar/` versions. Before publishing them:

- [ ] Company name, registration number and register (SSM or the foreign register) filled in on `verify-us.html` and `ar/verify-us.html`
- [ ] Privacy and terms pages match the lawyer-approved text
- [ ] Home page shows only offers the legal opinion cleared

The full site follows at Gate 5 (15 Feb 2027) after the checklist below.

## Preview locally

```bash
cd website && python3 -m http.server 8000
# open http://localhost:8000
```

## Before the full launch (task W3) — every box must be ticked

- [ ] Gate 3 passed: `privacy-policy.html`, `terms.html` and their Arabic versions match the
      lawyer-approved text (`../legal/05`, `../legal/06`)
- [ ] Legal opinion applied: if visa-only help needs a MOTAC licence, remove offer B from
      `services.html`, `destinations.html`, every `*-visa.html` page and the home page, in both languages
- [ ] Only signed institutions are named as partners anywhere
- [ ] Founder name, story and city confirmed (task F1) on `about.html` and `ar/about.html`
- [ ] Brand colours confirmed from the logo file (task M2); update `assets/site.css` tokens
- [ ] Domain registered (task W1); it is currently written as `mhn-international-route.netlify.app` (free address)
      in canonical, hreflang and Open Graph tags — replace across all pages if different
- [ ] Business email replaces the Gmail address if one is set up
- [ ] Analytics: replace `G-XXXXXXXXXX` with the real Google Analytics ID (57 pages). Until then
      `site.js` loads no analytics at all, even if a visitor accepts cookies
- [ ] Booking: create a free Calendly or Google Calendar appointment page and paste its URL into
      `BOOKING` at the top of `assets/site.js`. Until then every "Book a time" button opens the contact form
- [ ] Click-test every link in the "Book your next step" blocks (38 guide pages). The tourism-board
      links were chosen from known official sites but could not be opened from the build environment.
      Bahrain and Canada have no tourism link yet: add their official tourism-board sites if wanted
- [ ] Campus visits: only offer them once you can actually accompany students; never arrange or charge
      for transport or accommodation (that needs a MOTAC licence)
- [ ] Founder photo: replace the gold "M" circle on the home page with a real photo, and confirm the
      founder story is accurate in every detail (task F1)
- [ ] Family travel page (`family-travel.html`): keep it only if the legal opinion clears paid visa help
      (offer B); otherwise remove it and its menu and footer links
- [ ] "Can I get in?" checker (`can-i-get-in.html`): review its wording against the real entry rules
      from signed universities; it gives general guidance only
- [ ] Real photos of campuses and students (with written permission) to replace the illustrations
- [ ] Contact form tested on phone and desktop in both languages (it prepares a WhatsApp or email
      message; nothing is stored on a server)

## Hosting

Any free static host works. Two simple options:

- **GitHub Pages:** repository Settings → Pages → deploy from branch, folder `/website`
  (or move the files to `/docs`).
- **Vercel:** import the repository, set the root directory to `website`, framework "Other",
  no build command.

Point the registered domain at the host and turn on HTTPS.

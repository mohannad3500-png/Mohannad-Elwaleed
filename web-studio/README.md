# Web studio — demo sites

Three demo websites to show café, restaurant and clinic owners. The businesses are fictional;
every page carries a "demo" ribbon.

| Folder | Business | What it shows |
|---|---|---|
| `demos/cafe/` | Dalla & Bean (café) | Tabbed menu, opening hours, map, pickup order sent to WhatsApp |
| `demos/restaurant/` | Bayt Sufra (Arabic grill) | Signature dishes, full menu, table reservation, GrabFood/foodpanda/ShopeeFood links, reviews, family rooms and catering |
| `demos/clinic/` | Sakina Family Clinic | Services with guide fees, doctor profiles, appointment request with consent, emergency (999) notice, FAQ, privacy note |
| `demos/index.html` | — | Gallery page linking all three |

All three work on phones, switch between English and Arabic (right-to-left), and need no build step.
They are plain HTML and CSS; `demos/shared/` holds the language switch, the WhatsApp form script and base styles.

## Preview

Open `demos/index.html` in a browser, or run a local server:

```
cd web-studio/demos && python3 -m http.server 8000
```

then visit http://localhost:8000.

To show clients online, upload the `demos/` folder to Netlify (drag and drop), Cloudflare Pages or Vercel.
Each gives a free link you can send on WhatsApp.

## Turning a demo into a client site

1. Copy the demo folder and `shared/` into a new folder named after the client.
2. Replace the name, logo, colours (the `:root` block at the top of each page), menu or services, prices and hours.
3. Put the client's WhatsApp number in each form's `data-whatsapp=""` (digits only, with country code, e.g. `60123456789`), and in the floating button.
4. Replace the map search (`q=` in the iframe and the directions link) with the client's address.
5. Add the client's own photos. The demos use drawn shapes so nothing here needs a photo licence.
6. Replace sample reviews with real Google reviews, and delivery-app links with the client's store links.
7. Remove the demo ribbon and the `noindex` meta tag, then add the client's domain.

### Clinic sites: extra checks

- Show the clinic's real licence or registration number and each doctor's details only with their permission.
- No promises of results, no before-and-after claims, and no "best" or "cheapest" wording. Advertising of medical services in Malaysia is regulated, so ask the clinic to approve every claim.
- Keep the forms free of symptoms and medical details, and link the clinic's own privacy notice (PDPA).

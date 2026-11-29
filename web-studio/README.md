# Web studio: sales page and demo sites

A sales page plus three working demo websites to show café, restaurant and clinic owners.
The demo businesses are fictional, and every demo page carries a "demo" ribbon.

Live copy (private until shared from its Share menu): https://claude.ai/artifact/DnCzT5XwSkHY6dfWRyC4v8

| File | What it is |
|---|---|
| `demos/index.html` | Sales page: positioning, live demos, packages and prices, free mock-up offer, FAQ |
| `demos/cafe/` | Dalla & Bean (café): menu with WhatsApp order cart, QR table mode (`#table-7`), live "open now", digital stamp card |
| `demos/restaurant/` | Bayt Sufra (Arabic grill): Ramadan mode (`#ramadan`), table booking with day and time picker, group menu price calculator, pickup and delivery orders |
| `demos/clinic/` | Sakina Family Clinic: services and fees, doctor filters (female, Arabic, Malay), 7-day appointment picker, payment guide, emergency notice |
| `demos/shared/kit.js` | Shared engine: English / Bahasa Melayu / Arabic switch, live opening status in Malaysia time, WhatsApp cart and forms |
| `demos/shared/kit.css` | Shared styles for the cart, chips, forms and language switch |
| `demos/shared/img/` | Phone screenshots used on the sales page |

Every page works on phones, switches between three languages (Arabic right to left), and sends
orders, bookings and appointment requests to WhatsApp. Plain HTML, CSS and JavaScript; no build step.

## Before sending the sales page to anyone

1. Your WhatsApp number (+60 11-6221 0600) is set in `whatsapp:` near the bottom of `demos/index.html`;
   change it there (digits only, with country code) and in the two visible links on that page. The demo shops stay unconnected on purpose.
2. Check the studio name ("Mohannad Web Studio") and the prices. Both are in the `dict` blocks of `demos/index.html`.
3. The prices are suggestions for the Klang Valley. Adjust them to what you're comfortable charging.

## Preview

```
cd web-studio/demos && python3 -m http.server 8000
```

then open http://localhost:8000.

## Turning a demo into a client site

1. Copy the demo folder and `shared/` into a new folder named after the client.
2. Edit `window.SITE` at the bottom of the page: `whatsapp`, `hours`, the menu, services or doctors, and the
   text in `dict` (`en`, `ar`, `ms`). Colours are the `:root` block at the top.
3. Replace the map search link with the client's address, and the drawn art with the client's own photos.
4. Replace sample reviews with real Google reviews, and the delivery-app links with the client's store links.
5. Remove the demo ribbon and the `noindex` meta tag, then connect the client's domain.

### Clinic sites: extra checks

- Show the clinic's licence number, and each doctor's name and MMC number, only with their permission.
- No promises of results, no before-and-after claims, and no "best" or "cheapest". Medical advertising in
  Malaysia is regulated, so have the clinic approve every claim.
- Keep the forms free of symptoms and medical details, and link the clinic's own privacy notice (PDPA).

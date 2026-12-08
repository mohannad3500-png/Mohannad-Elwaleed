"""Builds the lead spreadsheet and a personal preview site for each top-10 lead.

    python3 web-studio/leads/build.py

Outputs:
  web-studio/leads/Leads-Klang-Valley.xlsx
  web-studio/demos/preview/<slug>/index.html   (served at /preview/<slug>/)
"""
import os
import re
import unicodedata
import urllib.parse

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

import json

from leads_data import BATCH4, LEADS, LOST, NEXT10, PIPELINE, TOP10
from profiles import SATAY_ITEMS, DENTAL, CAFE_LOCAL, GENERIC_GROUP, GENERIC_REVIEWS, PALETTE, RESTAURANT, palette_css, thai_or_malay_by_name

FIRST20 = TOP10 + NEXT10          # contacted first; ranked higher
PREVIEWS = [l[0] for l in LEADS]  # every business gets a preview

HERE = os.path.dirname(os.path.abspath(__file__))
DEMOS = os.path.join(HERE, '..', 'demos')
SITE = 'https://mohannad-web-studio.mhn-intl-route.workers.dev'
STUDIO_WA = '601162210600'


def slug(name):
    plain = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', plain.lower()).strip('-')


def digits(phone):
    return re.sub(r'\D', '', phone)


def is_mobile(phone):
    return digits(phone).startswith('601')


def template_for(kind):
    k = kind.lower()
    if any(w in k for w in ('dent', 'clinic', 'gp', 'specialist', 'eye')):
        return 'clinic'
    if any(w in k for w in ('café', 'cafe', 'bakery', 'patisserie', 'sweets')) and 'arab' not in k:
        return 'cafe'
    return 'restaurant'


def is_arab(kind):
    """Middle Eastern food in general: used for ranking."""
    return any(w in kind.lower() for w in ('arab', 'syrian', 'egyptian', 'iranian', 'turkish'))


def arabic_first(kind):
    """Arab-run cuisines: Arabic message and Arabic-first preview. Turkish and Iranian get English."""
    k = kind.lower()
    return 'malay-run' not in k and any(w in k for w in ('arab', 'syrian', 'egyptian'))


# ---------- preview pages ----------
RIBBON = {
    'en': 'Preview made for {n} by Mohannad Web Studio. Menu or services, prices and details are samples until you send yours. <a href=\\"https://wa.me/' + STUDIO_WA + '\\" target=\\"_blank\\" rel=\\"noopener\\">WhatsApp Mohannad →</a>',
    'ar': 'نموذج مُعدّ لـ{n} من مهند لتصميم المواقع. القائمة أو الخدمات والأسعار والتفاصيل أمثلة حتى ترسل بياناتك. <a href=\\"https://wa.me/' + STUDIO_WA + '\\" target=\\"_blank\\" rel=\\"noopener\\">راسل مهند ←</a>',
    'ms': 'Pratonton untuk {n} oleh Mohannad Web Studio. Menu atau perkhidmatan, harga dan butiran adalah contoh sehingga anda hantar milik anda. <a href=\\"https://wa.me/' + STUDIO_WA + '\\" target=\\"_blank\\" rel=\\"noopener\\">WhatsApp Mohannad →</a>',
}

# Per template: brand strings, placeholder address strings, area strings, rating claims, map query.
SWAPS = {
    'restaurant': {
        'brand': ['BAYT SUFRA', 'Bayt Sufra', 'بيت السُّفرة'],
        'address': ['[Client address], Jalan Ampang, Kuala Lumpur. Parking behind the building.',
                    '[عنوان العميل]، جالان أمبانغ، كوالالمبور. مواقف خلف المبنى.',
                    '[Alamat pelanggan], Jalan Ampang, Kuala Lumpur. Parkir di belakang bangunan.'],
        'area': ['Jalan Ampang', 'جالان أمبانغ'],
        'claims': [('<b>4.7★</b>', '<b>★★★★★</b>'), ('1,200+ Google reviews', 'your Google reviews'),
                   ('أكثر من ١٢٠٠ تقييم على Google', 'تقييماتك على Google'), ('1,200+ ulasan Google', 'ulasan Google anda')],
        'map': 'Jalan+Ampang+Kuala+Lumpur',
    },
    'cafe': {
        'brand': ['Dalla &amp; Bean', 'Dalla & Bean', 'دلّة وبن'],
        'address': ['[Client address], Bangsar, Kuala Lumpur · 3 min from Bangsar LRT',
                    '[عنوان العميل]، بنغسار، كوالالمبور · ٣ دقائق من محطة بنغسار',
                    '[Alamat pelanggan], Bangsar, Kuala Lumpur · 3 minit dari LRT Bangsar'],
        'area': ['Bangsar, KL', 'بنغسار، كوالالمبور'],
        'claims': [('<b>4.8★</b>', '<b>★★★★★</b>')],
        'map': 'Bangsar+Kuala+Lumpur',
    },
    'clinic': {
        'brand': ['Sakina Family Clinic', 'Klinik Keluarga Sakina', 'عيادة سكينة العائلية'],
        'address': ['[Client address], Cheras · ground floor, parking in front',
                    '[عنوان العميل]، تشيراس · الطابق الأرضي، مواقف أمام العيادة',
                    '[Alamat pelanggan], Cheras · tingkat bawah, parkir di hadapan'],
        'area': ['Cheras, KL', 'تشيراس، كوالالمبور'],
        'claims': [],
        'map': 'Cheras+Kuala+Lumpur',
    },
}


def set_key(s, key, values):
    """Replace key:"..." in the en, ar and ms dictionaries (in that order) of a template."""
    pat = re.compile(r'(?<=[{,\s])' + key + r':"(?:[^"\\]|\\.)*"')
    found = pat.findall(s)
    if len(found) != 3:
        raise SystemExit(f'key {key}: expected 3, found {len(found)}')
    order = iter(['en', 'ar', 'ms'])
    return pat.sub(lambda m: key + ':' + json.dumps(values[next(order)], ensure_ascii=False), s)


def replace_block(s, start, end, new):
    i = s.index(start)
    j = s.index(end, i)
    return s[:i] + new + s[j:]


def apply_profile(s, tpl, name, kind):
    """Give non-Arab businesses a sample menu and wording that fit their food."""
    if tpl == 'restaurant':
        prof = thai_or_malay_by_name(name, kind)
        if not prof:
            return s
        P = RESTAURANT[prof]
        s = replace_block(s, '  courses: [', '\n  art: {', '  courses: ' + json.dumps(P['courses'], ensure_ascii=False) + ',')
        menu = P['menu']
        if re.search(r'\b(sate|satay)\b', name.lower()):
            menu = SATAY_ITEMS + menu[:len(menu) - 3]
        s = replace_block(s, '  menu: [', '\n  dict: {', '  menu: ' + json.dumps(menu, ensure_ascii=False) + ',')
        for key, vals in {**P['text'], **GENERIC_REVIEWS, **GENERIC_GROUP}.items():
            s = set_key(s, key, vals)
        assert s.count('</head>') == 1
        if prof in PALETTE:
            s = s.replace('</head>', palette_css(prof))
    elif tpl == 'clinic' and 'dent' in kind.lower():
        s = replace_block(s, '  services: [', '\n  doctors: [', '  services: ' + json.dumps(DENTAL['services'], ensure_ascii=False) + ',')
        for old, new in DENTAL['swaps']:
            if old not in s:
                raise SystemExit('dental: not found ' + old)
            s = s.replace(old, new)
        for key, vals in DENTAL['text'].items():
            s = set_key(s, key, vals)
    elif tpl == 'cafe':
        s, n = re.subn(r'\{id:"dalla".*?\},\n', json.dumps(CAFE_LOCAL['swap_item'], ensure_ascii=False) + ',\n', s, count=1)
        if n != 1:
            raise SystemExit('cafe: dalla item not found')
        for key, vals in CAFE_LOCAL['text'].items():
            s = set_key(s, key, vals)
    return s


def build_preview(lead):
    name, kind, area, address, phone, presence, link, ar_name = lead
    tpl = template_for(kind)
    src = os.path.join(DEMOS, tpl, 'index.html')
    s = open(src, encoding='utf-8').read()
    sw = SWAPS[tpl]
    ar = ar_name or name
    s = apply_profile(s, tpl, name, kind)

    def must(old, new, count=None):
        nonlocal s
        if old not in s:
            raise SystemExit(f'{tpl}: expected text not found: {old!r}')
        s = s.replace(old, new) if count is None else s.replace(old, new, count)

    # Ribbon text (dict order in each template is en, ar, ms)
    order = iter(['en', 'ar', 'ms'])
    def rib(m):
        lang = next(order)
        return 'ribbon:"' + RIBBON[lang].format(n=ar if lang == 'ar' else name) + '"'
    s, n = re.subn(r'ribbon:"[^"]*"', rib, s)
    assert n == 3, (tpl, n)
    # Address, area, map, phone, claims
    for a in sw['address']:
        must(a, address)
    must(sw['area'][0], area)
    must(sw['area'][1], area)
    for old, new in sw['claims']:
        must(old, new)
    must(sw['map'], urllib.parse.quote_plus(name + ' ' + address))
    if tpl == 'clinic':
        must('+60 3-0000 0000', phone)
    if tpl == 'cafe':
        must('Dalla Club', name + ' Club')
        must('نادي الدلّة', 'نادي ' + ar)
        must('Kelab Dalla', 'Kelab ' + name)
    # Brand names: Arabic brand string gets the Arabic name where we have one
    must(sw['brand'][2], ar)
    must(sw['brand'][0], name)
    if sw['brand'][1] in s:
        s = s.replace(sw['brand'][1], name)
    if tpl == 'clinic':
        s = s.replace('Sakina', name)
    # WhatsApp goes to the business, so the owner sees a test order arrive on their own phone
    must('whatsapp: "",', 'whatsapp: "' + (digits(phone) if is_mobile(phone) else '') + '",\n  defaultLang: "' + ('ar' if arabic_first(kind) else 'en') + '",')
    # Paths: one folder deeper
    s = s.replace('../shared/', '../../shared/').replace('href="../index.html"', 'href="../../index.html"')
    s = s.replace('<title>', '<title>' + name + ' · Preview — ', 1)
    out_dir = os.path.join(DEMOS, 'preview', slug(name))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(s)
    return SITE + '/preview/' + slug(name) + '/'


# ---------- opening messages ----------
def message(lead, preview_url):
    """First contact for the spreadsheet: short, no link. The link goes only after they reply."""
    name, kind, area, address, phone, presence, link, ar_name = lead
    dead = 'business.site' in link
    t = template_for(kind)
    if not is_mobile(phone):
        return ('LANDLINE - call 3-5 pm: "Hello, is this ' + name + '? My name is Mohannad, I build websites here in KL. '
                'I made a free sample website with your name on it. Could I send it to the owner on WhatsApp? Which number should I use?"')
    if arabic_first(kind):
        seen = 'لاحظت أن رابط موقعكم هناك لم يعد يفتح' if dead else 'لاحظت أنه لا يوجد لكم موقع إلكتروني'
        return ('السلام عليكم، أنا مهند، أسكن في كوالالمبور وأصمم مواقع المطاعم. مررت على صفحة ' + (ar_name or name) +
                ' في خرائط Google و' + seen + '، فجهّزت لكم نموذج موقع مجاني باسمكم. هل تسمحون لي أرسل لكم الرابط؟')
    biz = {'clinic': 'clinics', 'cafe': 'cafés', 'restaurant': 'restaurants'}[t]
    seen = ('noticed your website link there no longer opens' if dead else
            'noticed it only links to a delivery or link page, not a website of your own' if presence == 'weak' else
            "noticed there's no website on it")
    if t == 'clinic' or 'malay' in kind.lower():
        mbiz = {'clinic': 'klinik', 'cafe': 'kafe', 'restaurant': 'restoran'}[t]
        mseen = ('perasan pautan laman web anda di situ tidak boleh dibuka lagi' if dead else
                 'perasan tiada laman web sendiri di situ')
        return ('Salam, saya Mohannad. Saya tinggal di KL dan buat laman web untuk ' + mbiz + '. Saya nampak ' + name +
                ' di Google Maps dan ' + mseen + ', jadi saya siapkan satu contoh laman web percuma dengan nama anda. Boleh saya hantar pautannya?')
    return ("Hi, I'm Mohannad. I live in KL and build websites for " + biz + '. I saw ' + name + ' on Google Maps and ' + seen +
            ', so I made a free sample website with your name on it. Can I send you the link?')


# ---------- spreadsheet ----------
YEMENI = ('hadram', 'yemen', 'mandi', 'saba', 'mandab', 'diwan', 'mukalla', 'aden')


def score(lead):
    """Ranking built from who actually replied (Dec 2026):
    Arab and Yemeni/Hadrami restaurants answered most; a dentist with a real problem answered;
    tiny warungs said no; businesses with a dead or outdated site have a reason to buy."""
    name, kind, area, address, phone, presence, link, ar_name = lead
    k, n = kind.lower(), name.lower()
    s = 0
    s += 4 if is_arab(kind) else 0                       # most replies came from here
    s += 2 if any(w in n for w in YEMENI) else 0         # Hadrami / Yemeni owners replied warmest
    s += 2 if is_mobile(phone) else 0                    # reachable on WhatsApp directly
    s += 3 if 'business.site' in link else 0             # their Google site is dead: clear reason
    s += 3 if presence == 'weak' and 'business.site' not in link else 0  # outdated site (Kheng Dental type)
    s += 2 if 'dent' in k else (1 if template_for(kind) == 'clinic' else 0)  # clinics pay more
    s += 1 if presence == 'none' else 0
    s -= 3 if any(w in n for w in ('warung', 'warong', 'gerai', 'kedai')) else 0  # small stalls said no
    s += 6 if name in PIPELINE and PIPELINE[name]['stage'] in ('hot', 'warm') else 0
    return s


def angle(lead):
    """The one reason this business should care, to open the conversation with."""
    name, kind, area, address, phone, presence, link, ar_name = lead
    t = template_for(kind)
    if 'business.site' in link:
        return 'Their Google site (business.site) was shut down: customers searching find a dead link.'
    if presence == 'weak' and link:
        return 'Weak web presence (' + link + '): a real site is a clear step up.'
    if 'dent' in kind.lower():
        return 'Patients find them on Google but cannot see treatments or book. WhatsApp booking + treatment list.'
    if t == 'clinic':
        return 'Opening hours, panel/insurance list and WhatsApp booking in one page. Front desk gets fewer calls.'
    if is_arab(kind):
        return 'Arabic + English menu, orders straight to their WhatsApp, no Grab commission.'
    if t == 'cafe':
        return 'Menu and photos in one link for Instagram bio; orders straight to WhatsApp.'
    return 'Menu with prices and WhatsApp orders, no delivery-app commission.'


def lead_status(name):
    if name in PIPELINE:
        return {'hot': 'Replied', 'warm': 'Replied', 'cold': 'Messaged', 'lost': 'Not interested'}[PIPELINE[name]['stage']]
    if name in FIRST20:
        return 'Messaged'
    return 'Not contacted'


STAGE_ORDER = {'hot': 0, 'warm': 1, 'cold': 2, 'lost': 3}
STAGE_FILL = {'hot': 'FFD6D6', 'warm': 'FFF1C9', 'cold': 'E4E7EE', 'lost': 'EEEEEE'}


def write_pipeline(ws, previews):
    """First sheet: everyone who has replied, what they said, and the exact next message."""
    ws.title = 'Pipeline'
    by_name = {l[0]: l for l in LEADS}
    head = ['Stage', 'Business', 'Phone', 'WhatsApp', 'What they said', 'What it means', 'Next step',
            'Message to send (copy)', 'Preview site', 'Done?']
    ws.append(head)
    items = sorted(PIPELINE.items(), key=lambda kv: STAGE_ORDER[kv[1]['stage']])
    for name, p in items:
        lead = by_name[name]
        pv = previews.get(name, '')
        msg = p['msg'].replace('{link}', pv)
        ws.append([p['stage'].upper(), name, lead[4], 'https://wa.me/' + digits(lead[4]), p['said'], p['means'],
                   p['next'], msg, pv, ''])
        r = ws.max_row
        for c in ws[r]:
            c.alignment = Alignment(wrap_text=True, vertical='top')
            c.fill = PatternFill('solid', fgColor=STAGE_FILL[p['stage']])
        for col, label in ((4, 'Open WhatsApp'), (9, 'Open preview')):
            c = ws.cell(row=r, column=col)
            if str(c.value).startswith('http'):
                c.hyperlink = c.value
                c.font = Font(color='1F4FD6', underline='single')
                c.value = label
    for name, why in LOST:
        ws.append(['LOST', name, '', '', why, 'Do not contact again.', '', '', '', ''])
        for c in ws[ws.max_row]:
            c.alignment = Alignment(wrap_text=True, vertical='top')
            c.fill = PatternFill('solid', fgColor=STAGE_FILL['lost'])
    ws.append([])
    notes = [
        'What the replies taught us (7 Dec 2026)',
        '1. Arab and Hadrami/Yemeni restaurants reply most. Write to them in Arabic. They are now at the top of the Leads sheet.',
        '2. Vague follow-ups ("you didn\'t get back to me") confuse owners. Every follow-up says who you are, what you sent, the price, and one yes/no question.',
        '3. The old prices (RM 990+) killed a warm lead. Always say "RM 499 one time, pay after you see it".',
        '4. Small warungs say no. They are ranked lower now.',
        '5. A real problem sells: a dead Google site, or a site with the old name. Lead with it (Angle column on the Leads sheet).',
        '6. Voice notes and visits beat text with warm leads. After two texts, send a 30-second voice note or walk in.',
        '7. Ask everyone, even a no, for a referral. Richiamo CBD 3 closed but gave us SetiaWalk.',
        'Goal this week: close ONE site, even at RM 499 with a review in return. The first customer\'s site and review sell the next ten.',
    ]
    for i, t in enumerate(notes):
        ws.append([t])
        if i == 0:
            ws.cell(row=ws.max_row, column=1).font = Font(bold=True, size=13)
    for idx, w in enumerate([8, 28, 17, 14, 40, 40, 40, 70, 13, 8], start=1):
        ws.column_dimensions[ws.cell(row=1, column=idx).column_letter].width = w
    for c in ws[1]:
        c.font = Font(bold=True, color='FFFFFF')
        c.fill = PatternFill('solid', fgColor='121428')
    ws.freeze_panes = 'C2'


def main():
    previews = {}
    for lead in LEADS:
        if lead[0] in PREVIEWS:
            previews[lead[0]] = build_preview(lead)
    missing = set(PREVIEWS) - set(previews)
    assert not missing, missing

    wb = Workbook()
    write_pipeline(wb.active, previews)
    ws = wb.create_sheet('Leads')
    head = ['Priority', 'Business', 'Type', 'Area', 'Address', 'Phone', 'WhatsApp', 'Website now',
            'Preview site', 'Google Maps', 'Opening message', 'Status', 'Date contacted', 'Next step', 'Angle (why they should care)']
    ws.append(head)
    # WhatsApp numbers only (mobile, 601...). Landlines stay in leads_data.py for calls or walk-ins later.
    rows = sorted([l for l in LEADS if is_mobile(l[4]) and l[0] not in PIPELINE], key=lambda l: -score(l))
    for i, lead in enumerate(rows, start=2):
        name, kind, area, address, phone, presence, link, ar_name = lead
        wa = 'https://wa.me/' + digits(phone) if is_mobile(phone) else 'Landline: call or visit'
        maps = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote_plus(name + ' ' + address)
        pv = previews.get(name, '')
        now = 'None' if presence == 'none' else link
        prio = 'A' if score(lead) >= 9 else ('B' if score(lead) >= 5 else 'C')
        st = lead_status(name)
        nxt = 'One follow-up with the RM 499 price, then stop' if st == 'Messaged' else ''
        if name in {b[0] for b in BATCH4}:
            nxt = 'NEW 8 Dec: matches the businesses that replied. Message first.'
        ws.append([prio, name, kind, area, address, phone, wa, now, pv, maps, message(lead, pv),
                   st, '', nxt, angle(lead)])
        for col in (7, 9, 10):
            c = ws.cell(row=i, column=col)
            if str(c.value).startswith('http'):
                c.hyperlink = c.value
                c.font = Font(color='1F4FD6', underline='single')
                c.value = {7: 'Open WhatsApp', 9: 'Open preview', 10: 'Check on Maps'}[col]
        ws.cell(row=i, column=11).alignment = Alignment(wrap_text=True, vertical='top')
    dv = DataValidation(type='list', formula1='"Not contacted,Messaged,Replied,Meeting booked,Mock-up sent,Won,Not interested"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f'L2:L{len(rows) + 1}')
    widths = [8, 32, 18, 16, 40, 17, 15, 30, 14, 14, 70, 15, 14, 24, 50]
    for idx, w in enumerate(widths, start=1):
        ws.column_dimensions[ws.cell(row=1, column=idx).column_letter].width = w
    for c in ws[1]:
        c.font = Font(bold=True, color='FFFFFF')
        c.fill = PatternFill('solid', fgColor='121428')
    ws.freeze_panes = 'C2'
    ws.auto_filter.ref = ws.dimensions

    g = wb.create_sheet('How to use')
    guide = [
        ['How to work this list'],
        [''],
        ['0. Start every day on the Pipeline sheet: the people who already replied. Send their next message before any new chat.'],
        ['1. Then priority A on the Leads sheet: Arab and Hadrami restaurants, dead Google sites, outdated sites and dentists. Open with the Angle column.'],
        ['2. Before messaging, tap "Check on Maps": confirm the business is open and still has no website. Listings can be out of date.'],
        ['3. Rows with an "Open preview" link have a personal preview site ready: send that link.'],
        ['4. Copy the opening message, change anything that does not fit, and send it from your own WhatsApp. One message each, never in bulk.'],
        ['5. Better still: visit in person between 3 and 5 pm, when it is quiet. Show the preview site on your phone.'],
        ['6. Update the Status column the same day. Follow up once after 3 days if there is no reply, then stop.'],
        ['7. If someone says no or asks you to stop, mark "Not interested" and do not contact them again.'],
        [''],
        ['Landlines (03 numbers) cannot receive WhatsApp: call, or visit.'],
        ['Preview sites go to the business\'s own WhatsApp when the owner tests an order. That is the point: they see it work.'],
        ['Source: TomTom Maps search, 29 Nov 2026. ' + str(len(LEADS)) + ' businesses after removing chains, hotels and businesses with their own website.'],
    ]
    for r in guide:
        g.append(r)
    g.column_dimensions['A'].width = 120
    g['A1'].font = Font(bold=True, size=14)

    out = os.path.join(HERE, 'Leads-Klang-Valley.xlsx')
    wb.save(out)
    print('leads:', len(LEADS), 'previews:', len(previews), '->', out)
    for n, u in previews.items():
        print(' ', n, u)


if __name__ == '__main__':
    main()

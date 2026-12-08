"""Builds the sales playbook page from the lead list.

    python3 web-studio/leads/playbook.py   ->  web-studio/leads/playbook.html
"""
import json
import os
import urllib.parse

from build import PREVIEWS, SITE, arabic_first, digits, is_mobile, score, slug, template_for
from leads_data import BATCH4, LEADS, NEXT10, PIPELINE, TOP10


def pipe(name):
    if name not in PIPELINE:
        return None
    p = dict(PIPELINE[name])
    p['msg'] = p['msg'].replace('{link}', SITE + '/preview/' + slug(name) + '/')
    return p


def pst(name):
    """Starting status in the playbook, from the chats so far. The phone's own saved status wins."""
    if name in PIPELINE:
        return 'replied' if PIPELINE[name]['stage'] in ('hot', 'warm') else 'messaged'
    return 'messaged' if name in TOP10 + NEXT10 else ''

HERE = os.path.dirname(os.path.abspath(__file__))

ZONES = [  # (zone, keywords matched against the area name), checked in order
    ('Klang', ['klang']),
    ('Shah Alam', ['shah alam', 'ttdi jaya']),
    ('Gombak & Batu Caves', ['melewar', 'gombak', 'batu caves']),
    ('Ampang & Jelatek', ['ampang', 'jelatek', 'kemensah']),
    ('Kajang & Bangi', ['bangi', 'kajang']),
    ('Cheras & Maluri', ['cheras', 'alam damai', 'connaught', 'midah', 'segar', 'cuepacs', 'bukit mewah', 'maluri', 'pandan', 'tun razak']),
    ('KL city centre', ['kl city', 'klcc', 'bukit bintang', 'chinatown', 'pudu', 'kampung baru']),
    ('Petaling Jaya', ['pj', 'paramount', 'damansara jaya']),
    ('Subang & USJ', ['ss15', 'usj']),
    ('Puchong', ['puchong', 'bandar puteri']),
    ('Mont Kiara & Hartamas', ['mont kiara', 'hartamas']),
    ('Bangsar', ['bangsar', 'lucky garden']),
    ('Seri Kembangan', ['kembangan', 'the mines']),
    ('Cyberjaya & Putrajaya', ['cyberjaya', 'putrajaya']),
    ('Wangsa Maju', ['wangsa']),
]


def zone(area):
    a = area.lower()
    for z, keys in ZONES:
        if any(k in a for k in keys):
            return z
    return area



def main():
    rows = []
    for lead in sorted([l for l in LEADS if is_mobile(l[4])], key=lambda l: -score(l)):  # WhatsApp numbers only
        name, kind, area, address, phone, presence, link, ar_name = lead
        t = template_for(kind)
        sc = score(lead)
        rows.append({
            'id': slug(name), 'name': name, 'addr': address, 'zone': zone(area), 'ar': ar_name, 't': t, 'kind': kind, 'area': area, 'phone': phone,
            'wa': digits(phone) if is_mobile(phone) else '',
            'preview': SITE + '/preview/' + slug(name) + '/' if name in PREVIEWS else '',
            'maps': 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote_plus(name + ' ' + address),
            'presence': presence, 'dead': 'business.site' in link,
            'lang': 'ar' if arabic_first(kind) else ('ms' if t == 'clinic' or 'malay' in kind.lower() else 'en'),
            'prio': 'A' if sc >= 9 else ('B' if sc >= 5 else 'C'),
            'pst': pst(name),
            'pipe': pipe(name),
            'fresh': name in {b[0] for b in BATCH4},
        })
    tpl = open(os.path.join(HERE, 'playbook_template.html'), encoding='utf-8').read()
    data = json.dumps(rows, ensure_ascii=False).replace('</', '<\\/')
    out = os.path.join(HERE, 'playbook.html')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(tpl.replace('__LEADS__', data))
    print('playbook:', len(rows), 'businesses ->', out)


if __name__ == '__main__':
    main()

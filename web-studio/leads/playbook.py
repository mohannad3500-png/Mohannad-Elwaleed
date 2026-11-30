"""Builds the sales playbook page from the lead list.

    python3 web-studio/leads/playbook.py   ->  web-studio/leads/playbook.html
"""
import json
import os
import urllib.parse

from build import PREVIEWS, SITE, arabic_first, digits, is_mobile, score, slug, template_for
from leads_data import LEADS

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    rows = []
    for lead in sorted(LEADS, key=lambda l: -score(l)):
        name, kind, area, address, phone, presence, link, ar_name = lead
        t = template_for(kind)
        sc = score(lead)
        rows.append({
            'id': slug(name), 'name': name, 'ar': ar_name, 't': t, 'kind': kind, 'area': area, 'phone': phone,
            'wa': digits(phone) if is_mobile(phone) else '',
            'preview': SITE + '/preview/' + slug(name) + '/' if name in PREVIEWS else '',
            'maps': 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote_plus(name + ' ' + address),
            'presence': presence, 'dead': 'business.site' in link,
            'lang': 'ar' if arabic_first(kind) else ('ms' if t == 'clinic' or 'malay' in kind.lower() else 'en'),
            'prio': 'A' if sc >= 8 else ('B' if sc >= 4 else 'C'),
        })
    tpl = open(os.path.join(HERE, 'playbook_template.html'), encoding='utf-8').read()
    data = json.dumps(rows, ensure_ascii=False).replace('</', '<\\/')
    out = os.path.join(HERE, 'playbook.html')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(tpl.replace('__LEADS__', data))
    print('playbook:', len(rows), 'businesses ->', out)


if __name__ == '__main__':
    main()

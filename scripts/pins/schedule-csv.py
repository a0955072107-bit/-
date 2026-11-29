#!/usr/bin/env python3
"""產生 12/3 起的 Pinterest 排程 CSV（sales/pins/pinterest-2026-12-03.csv）。
用法：python3 scripts/pins/schedule-csv.py
- 新款 dental＋tcm／canton／hair／tutor：用 pinterest-dental-2026-12.csv、pinterest-new4-2026-12.csv 的 a／b／c／e 列（d 留下一批）。
- h 樣式（大手機＋功能清單，英文）、i 樣式（繁中）的列在這裡產生；圖用 make.js 產（VARIANTS=h,i）。
- 主題標籤只留英數字元（& 和逗號不會切壞標籤）。
- 每天 10 張、台灣 09:00～23:00（寫成 UTC，格式和 bulk-csv.py 一樣）；同一天同一連結不重複。
"""
import csv, json, re, datetime, pathlib
root = pathlib.Path(__file__).resolve().parent.parent.parent
P = root / 'sales/pins'
BASE = 'https://a0955072107-bit.github.io/-/pins/'
UTM = '?utm_source=pinterest&utm_medium=pin&utm_content='
data = {d['slug'].replace('/', '-'): d for d in json.load(open(root / 'scripts/pins/data.json', encoding='utf-8'))}

def hashtags(words):
    return ' '.join('#' + re.sub(r'[^A-Za-z0-9]', '', w.lower()) for w in words)

# h 樣式：每款的說明用名詞、功能（正常大小寫）、關鍵字、標籤
TAIL = ['html website template', 'small business website', 'one page website']
H = {
    'restaurant': ('restaurant and café website', 'a tabbed menu, a live open/closed badge, a reservation form',
                   ['restaurant website template', 'cafe website template'], ['restaurant website template', 'cafe website template', 'small business website']),
    'beauty': ('hair and nail salon website', 'a price list, a filterable portfolio, chat booking',
               ['hair salon website template', 'nail salon website template'], ['hair salon website template', 'nail salon website template', 'small business website']),
    'fitness': ('gym and personal training website', 'a weekly timetable, a pricing toggle, a free-trial form',
                ['gym website template', 'personal trainer website template'], ['gym website template', 'personal trainer website template', 'small business website']),
    'clinic': ('dental and medical clinic website', "today's hours, a clinic schedule, online booking",
               ['dental clinic website template', 'medical clinic website template'], ['dental clinic website template', 'medical clinic website template', 'small business website']),
    'consulting': ('law, accounting and consulting firm website', 'practice areas, team profiles, a consultation form',
                   ['law firm website template', 'accounting firm website template', 'consulting website template'], ['consulting website template', 'law firm website template', 'small business website']),
    'realestate': ('real estate agent website', 'listing search, an agent profile, viewing requests',
                   ['real estate website template', 'realtor website template'], ['real estate website template', 'realtor website template', 'small business website']),
    'bakery': ('bakery and dessert shop website', "this week's bakes, an order builder, a pickup form",
               ['bakery website template', 'dessert shop website template'], ['bakery website template', 'dessert shop website template', 'small business website']),
    'tea': ('bubble tea shop website', 'a drink customiser, menu tabs, a branch locator',
            ['bubble tea shop website template', 'cafe website template'], ['bubble tea website template', 'cafe website template', 'small business website']),
    'contractor': ('contractor and handyman website', 'an emergency toggle, a price guide, a quote form',
                   ['contractor website template', 'handyman website template'], ['contractor website template', 'handyman website template', 'small business website']),
    'cleaning': ('home cleaning service website', 'an instant quote, a room checklist, a booking form',
                 ['cleaning service website template', 'cleaning business website template'], ['cleaning service website template', 'cleaning business website template', 'small business website']),
}
# Motion 款：CSV 標題用的名稱、說明開頭、功能
M = {
    'motion-saas': ('Animated SaaS Landing Page Template', 'animated SaaS landing page', 'a WebGL hero, scroll story, pricing animation', 'saas landing page template'),
    'motion-portfolio': ('Animated Creative Portfolio Website Template', 'animated creative portfolio', 'letter assembly, cursor previews, a flow-field canvas', 'portfolio website template'),
    'motion-restaurant': ('Animated Fine Dining Website Template', 'animated fine dining website', 'ember particles, course scrollytelling, iris reveals', 'restaurant website template'),
    'motion-wedding': ('Animated Wedding Website Template', 'animated wedding website', 'an envelope intro, a drawn story path, a flip countdown', 'wedding website template'),
    'motion-realestate': ('Animated Luxury Residences Website Template', 'animated luxury residences website', 'a self-drawing facade, a pinned floor plan, map pin drops', 'real estate website template'),
}
# e 樣式說明改寫（原本「your <cat> business ... with <pills 小寫>」不通順）
E_FIX = {
    'hair-e': 'a large-type price list and stylist booking',
    'canton-e': 'a bilingual tabbed menu and a pickup order form',
    'tcm-e': 'first-visit steps and a practitioner schedule',
    'dental-e': "a today's-hours board and first-visit steps",
    'tutor-e': 'a grade picker and a classes & tuition section',
}
E_NAME = {'hair-e': 'hair studio', 'canton-e': 'Cantonese restaurant', 'tcm-e': 'acupuncture clinic', 'dental-e': 'dental clinic', 'tutor-e': 'learning center'}

def langs(d):
    return 'English, Chinese, Japanese and Spanish' if d.get('es') else 'English, Chinese and Japanese'

def series(items):  # "a, b, c" -> "a, b, c and a free hosting guide"
    return items + ' and a free hosting guide'

def h_row(name, board):
    d = data[name]
    if name in M:
        title_name, noun, feats, kw1 = M[name]
        kws = ['animated website template', kw1] + TAIL[:2]
        desc = (f'A ready-to-launch {noun} with {series(feats)}. All animation is hand-coded, no libraries. '
                f'Mobile-friendly, pure HTML, includes {langs(d)} versions. Buy once, no monthly fees.')
        tags = ['animated website template', kw1, 'html website template']
        title = f'{title_name}, Ready to Launch — Buy Once, No Monthly Fees'
    else:
        noun, feats, kw, tags = H[name]
        kws = kw + TAIL
        desc = (f'A ready-to-launch {noun} with {series(feats)}. '
                f'Mobile-friendly, pure HTML, includes {langs(d)} versions. Buy once, no monthly fees.')
        title = f"{d['cat']} Website, Ready to Launch — Buy Once, No Monthly Fees"
    return dict(Title=title, file=f'{name}-h', board=board, Description=desc + '\n\n' + hashtags(tags),
                link=d['url'], Keywords=', '.join(kws))

def i_row(name):
    d = data[name]; zh = d['zh']
    kws = ['動態網站模板', '網站模板', 'animated website template', 'html website template', '一頁式網站']
    desc = (f'{zh}網站模板，動畫效果不需外掛套件。一次買斷、沒有月費，手機也好用；'
            '內建中英日多語切換、LINE 和電話按鈕，可免費放到 Netlify 或 GitHub Pages 架站。商品頁為英文，內含中文教學。')
    return dict(Title=f'{zh}網站模板｜一次買斷・沒有月費・中英日多語切換', file=f'{name}-i', board='Animated Website Templates',
                Description=desc + '\n\n' + hashtags(['animated website template', 'website template', 'html website template']),
                link=d['url'], Keywords=', '.join(kws))

prev = {}
for f in ('pinterest-dental-2026-12.csv', 'pinterest-new4-2026-12.csv'):
    for r in csv.DictReader(open(P / f, encoding='utf-8-sig')):
        prev[r['Media URL'].rsplit('/', 1)[1].rsplit('.', 1)[0]] = r

def prev_row(key):
    r = prev[key]; desc = re.sub(r'(#\S*?)・', r'\1', r['Description'])  # 日文標籤裡的「・」會把標籤切斷
    if key in E_FIX:
        body, tags = desc.split('\n\n', 1)
        d = data[key[:-2]]
        body = (f'Customers want more than hours and a phone number. Give your {E_NAME[key]} a real website with '
                f'{E_FIX[key]}, in {langs(d)}. One-time price, you own it.')
        desc = body + '\n\n' + tags
    return dict(Title=r['Title'], file=key, board=r['Pinterest board'], Description=desc, link=r['Link'].split('?')[0], Keywords=r['Keywords'])

new5 = ['dental', 'tcm', 'canton', 'hair', 'tutor']; order = ['a', 'b', 'c', 'e']
mot = ['motion-saas', 'motion-portfolio', 'motion-restaurant', 'motion-wedding', 'motion-realestate']
motion_rows = [h_row(m, 'Animated Website Templates') for m in mot] + [i_row(m) for m in mot[1:] + mot[:1]]
motion_days = [motion_rows[0:3], motion_rows[3:6], motion_rows[6:8], motion_rows[8:10]]
fills = []
for a, b in zip(['restaurant', 'beauty', 'fitness', 'clinic', 'consulting'], ['realestate', 'bakery', 'tea', 'contractor', 'cleaning']):
    fills += [h_row(a, 'Small Business Website Templates'), h_row(b, 'Small Business Website Ideas')]
fill_days = [fills[0:2], fills[2:4], fills[4:7], fills[7:10]]
hours = [9, 11, 12, 14, 15, 17, 18, 20, 21, 23]
start = datetime.date(2026, 12, 3); out = []
for day in range(4):
    n = [prev_row(f'{p}-{order[(i + day) % 4]}') for i, p in enumerate(new5)]
    o = motion_days[day] + fill_days[day]; seq = []
    while n or o:
        if n: seq.append(n.pop(0))
        if o: seq.append(o.pop(0))
    for k, r in enumerate(seq):
        t = datetime.datetime.combine(start + datetime.timedelta(days=day), datetime.time(hours[k])) - datetime.timedelta(hours=8)
        out.append({'Title': r['Title'][:100], 'Media URL': BASE + r['file'] + '.jpg', 'Pinterest board': r['board'], 'Thumbnail': '',
                    'Description': r['Description'][:500], 'Link': r['link'] + UTM + r['file'],
                    'Publish date': t.strftime('%Y-%m-%dT%H:%M:%S'), 'Keywords': r['Keywords']})
dst = P / 'pinterest-2026-12-03.csv'
with open(dst, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(f'✓ {dst.name}：{len(out)} 張')

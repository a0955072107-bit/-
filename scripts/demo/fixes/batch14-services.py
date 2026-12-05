"""第 14 批（L0164～L0171）預覽的服務卡修正：服務卡只放對方官網列的服務。
用法：python3 scripts/demo/fixes/batch14-services.py [slug ...]   （不給 slug 就全部）
重跑 make-demo 會蓋掉這些修改，重跑後要再跑一次本腳本。
各家服務的出處（12/5 查官網）：
- L0164 A Tooth Company：官網服務頁列檢查洗牙、補牙、牙冠、根管等（12/5 查核部）→ 留檢查洗牙、補牙與牙冠、根管治療
- L0165 Super Acucare：acupuncture、cupping、moxibustion、body massage、foot reflexology
- L0167 CMCD：tax、accounting、audit、advisory、global business services（另有 wealth management，不放）
- L0168 Lake Hills：acupuncture、massage、cupping、TCM assessments、pain management
- L0169 Integrated Oriental Medicine：acupuncture、herbal medicine；病症列 back pain、headaches 等
- L0171 Kang：acupuncture、Chinese herbal medicine
（L0166、L0170 12/5 查核後不寄，預覽已刪）
"""
import pathlib, re, sys
import opencc

ROOT = pathlib.Path(__file__).resolve().parents[3]
TW2SP = opencc.OpenCC('tw2sp')

CLINIC = {
    'a-tooth-company-chicago': {
        ('Children’s dentistry', '兒童牙科'): ('Root canals', 'Root canal treatment to save a tooth with a damaged nerve, with each step explained.',
                                            '根管治療', '神經受損的牙齒用根管治療保留下來，每個步驟都先說明。'),
        ('Implants', '植牙'): None,
        ('Orthodontics', '矯正'): None,
        ('Whitening', '美白'): None,
    },
    'super-acucare-acupuncture-clinic-philadelphia': {
        ('Chinese herbal medicine', '中藥調理'): ('Moxibustion', 'Warming moxibustion alongside acupuncture, explained before your session.',
                                              '艾灸', '搭配針灸的溫灸，治療前先說明。'),
        ('Tui na massage', '推拿'): ('Body massage', 'Full-body massage and acupressure.', '推拿按摩', '全身推拿和穴位按壓。'),
        ('Pain and sports care', '痠痛與運動傷害'): ('Foot reflexology', 'Foot reflexology sessions.', '足底按摩', '足底反射區按摩。'),
        ('Wellness visits', '日常養生'): None,
    },
    'lake-hills-acupuncture-oriental-medicine-bellevue': {
        ('Chinese herbal medicine', '中藥調理'): ('Chinese medicine assessments', 'A traditional Chinese medicine assessment and a treatment plan made for you.',
                                              '中醫評估', '中醫評估，再替您安排治療計畫。'),
        ('Tui na massage', '推拿'): ('Massage', 'Massage as part of your treatment.', '按摩', '治療中搭配按摩。'),
        ('Pain and sports care', '痠痛與運動傷害'): ('Pain management', 'Pain management visits.', '疼痛相關看診', '疼痛相關的看診。'),
        ('Wellness visits', '日常養生'): None,
    },
    'integrated-oriental-medicine-bellevue': {
        ('Cupping', '拔罐'): None,
        ('Tui na massage', '推拿'): None,
        ('Pain and sports care', '痠痛與運動傷害'): ('Back pain and headaches', 'Back pain, headaches and migraines are among the concerns listed on the clinic’s site.', '背痛與頭痛', '診所網站列出的看診項目包括背痛、頭痛和偏頭痛。'),
        ('Wellness visits', '日常養生'): None,
    },
    'kang-acupuncture-herbal-medicine-center-bellevue': {
        ('Cupping', '拔罐'): None,
        ('Tui na massage', '推拿'): None,
        ('Pain and sports care', '痠痛與運動傷害'): None,
        ('Wellness visits', '日常養生'): None,
    },
}
TEXT = {
    'kang-acupuncture-herbal-medicine-center-bellevue': {
        'en': [('<th scope="row">Wednesday</th><td class="closed">Closed</td>', '<th scope="row">Wednesday</th><td class="closed">By appointment</td>'),
               ('<th scope="row">Saturday</th><td class="closed">Closed</td>', '<th scope="row">Saturday</th><td class="closed">By appointment</td>'),
               ('<th scope="row">Sunday</th><td class="closed">Closed</td>', '<th scope="row">Sunday</th><td class="closed">By appointment</td>'),
               ('Wed Closed', 'Wed by appointment'), ('Sat and Sun Closed', 'Sat and Sun by appointment')],
        'zh-TW': [('<th scope="row">星期三</th><td class="closed">休診</td>', '<th scope="row">星期三</th><td class="closed">只限預約</td>'),
                  ('<th scope="row">星期六</th><td class="closed">休診</td>', '<th scope="row">星期六</th><td class="closed">只限預約</td>'),
                  ('<th scope="row">星期日</th><td class="closed">休診</td>', '<th scope="row">星期日</th><td class="closed">只限預約</td>'),
                  ('週三 休診', '週三 只限預約'), ('週六、週日 休診', '週六、週日 只限預約')],
    },
}
# 中文說明誤帶進名單的內部備註（12/5 審查部）：把「內部：」到句尾整段拿掉
LEAK = re.compile(r'(?:／\s*)?[內内]部：[^<"。]*')
CONSULTING = {
    'cmcd-llc-houston': [
        ('Tax', 'Tax returns and tax planning for individuals and businesses.', '稅務', '個人與企業的報稅和稅務規劃。'),
        ('Accounting', 'Bookkeeping and accounting so your numbers stay organized all year.', '會計', '記帳與會計，讓帳目全年都清楚。'),
        ('Audit', 'Audit services for businesses and organizations.', '審計', '企業與機構的審計服務。'),
        ('Advisory', 'Advice on business structure, growth and financial decisions.', '顧問', '公司架構、發展和財務決策的建議。'),
        ('Global business services', 'Help for businesses working across the US and abroad.', '跨國商務服務', '協助在美國和海外都有業務的公司。'),
    ],
}

CARD = re.compile(r'(      <article class="card svc reveal">\n        <div class="svc-icon">.*?</div>\n        <h3>)(.*?)(</h3>\n        <p>)(.*?)(</p>\n      </article>\n)')
SERVICE = re.compile(r'      <article class="service"><span class="no">\d+</span><h3>.*?</h3><p>.*?</p><a href="(tel:[^"]*)">(.*?)</a></article>\n')


def conv(lang, s):
    return TW2SP.convert(s) if lang == 'zh-CN' else s


def fix(slug):
    d = ROOT / 'demos' / slug
    for lang in ('en', 'zh-TW', 'zh-CN'):
        p = d / lang / 'index.html'
        t = p.read_text(encoding='utf-8')
        head, body = t.split('</style>', 1)
        if slug in CLINIC:
            todo = {(k[0] if lang == 'en' else conv(lang, k[1])): v for k, v in CLINIC[slug].items()}
            done = set()

            def card(m):
                if m.group(2) not in todo:
                    return m.group(0)
                done.add(m.group(2))
                v = todo[m.group(2)]
                if v is None:
                    return ''
                h, para = (v[0], v[1]) if lang == 'en' else (conv(lang, v[2]), conv(lang, v[3]))
                return m.group(1) + h + m.group(3) + para + m.group(5)
            body = CARD.sub(card, body)
            missing = set(todo) - done
            if missing:
                sys.exit(f'{slug} {lang}: 找不到服務卡 {missing}')
        if slug in CONSULTING:
            cards = list(SERVICE.finditer(body))
            if len(cards) != 6:
                sys.exit(f'{slug} {lang}: 服務卡數量不是 6（{len(cards)}）')
            tel, ask = cards[0].group(1), cards[0].group(2)
            new = ''.join(f'      <article class="service"><span class="no">{i:02d}</span><h3>{(h if lang == "en" else conv(lang, zh))}</h3>'
                          f'<p>{(para if lang == "en" else conv(lang, zp))}</p><a href="{tel}">{ask}</a></article>\n'
                          for i, (h, para, zh, zp) in enumerate(CONSULTING[slug], 1))
            body = body[:cards[0].start()] + new + body[cards[-1].end():]
        reps = TEXT.get(slug, {})
        reps = reps.get(lang) or ([(conv(lang, a), conv(lang, b)) for a, b in reps.get('zh-TW', [])] if lang == 'zh-CN' else [])
        for a, b in reps:
            if a not in head + body:
                sys.exit(f'{slug} {lang}: 找不到 {a[:50]!r}')
            head, body = head.replace(a, b), body.replace(a, b)
        if lang != 'en':
            head, body = LEAK.sub('', head), LEAK.sub('', body)
        p.write_text(head + '</style>' + body, encoding='utf-8')
    print(f'✓ {slug}')


if __name__ == '__main__':
    for s in (sys.argv[1:] or list(CLINIC) + list(CONSULTING)):
        if not (ROOT / 'demos' / s).is_dir():
            print(f'- {s}：預覽已刪，略過')
            continue
        fix(s)

"""第 20 批（L0200～L0205，美國）預覽修正：服務卡只放對方官網列的服務。
用法：python3 scripts/demo/fixes/batch20-services.py [slug ...]。重跑 make-demo 後要再跑一次。
服務出處（12/5 查官網）：TCL 針灸、拔罐；Mason（Dr. Yang）中藥、臉部回春、痠痛、婦科等；Yangming 針灸、艾灸、拔罐、中藥、刮痧、美容針灸；
AHWC 針灸、中藥、拔罐、按摩、刮痧、臉部回春；China Spring 針灸、中藥、拔罐刮痧、艾灸、推拿、美容針灸；Dr. Wang（Fitchburg）Services 頁：針灸、推拿、中藥、刮痧、拔罐、耳穴、營養。
"""
import pathlib, re, sys
import opencc

ROOT = pathlib.Path(__file__).resolve().parents[3]
TW2SP = opencc.OpenCC('tw2sp')

CLINIC = {
    'tcl-acupuncture-wellness-center-pittsburgh': {
        ('Chinese herbal medicine', '中藥調理'): None,
        ('Tui na massage', '推拿'): None,
        ('Pain and sports care', '痠痛與運動傷害'): None,
        ('Wellness visits', '日常養生'): None,
    },
    'acupuncture-wellness-center-of-cincinnati-and-mason-mason': {
        ('Cupping', '拔罐'): None,
        ('Tui na massage', '推拿'): ('Facial rejuvenation', 'Facial acupuncture, explained before your session.', '臉部回春', '臉部針灸，治療前先說明。'),
        ('Wellness visits', '日常養生'): None,
    },
    'yangming-acupuncture-louisville': {
        ('Tui na massage', '推拿'): ('Moxibustion', 'Warming moxibustion alongside acupuncture, explained before your session.', '艾灸', '搭配針灸的溫灸，治療前先說明。'),
        ('Pain and sports care', '痠痛與運動傷害'): ('Gua sha', 'Gua sha alongside acupuncture, explained before your session.', '刮痧', '搭配針灸的刮痧，治療前先說明。'),
        ('Wellness visits', '日常養生'): ('Cosmetic acupuncture', 'Facial acupuncture, explained before your session.', '美容針灸', '臉部針灸，治療前先說明。'),
    },
    'acupuncture-herbal-wellness-center-louisville': {
        ('Tui na massage', '推拿'): ('Massage', 'Massage as part of your care.', '按摩', '治療中搭配按摩。'),
        ('Pain and sports care', '痠痛與運動傷害'): ('Gua sha', 'Gua sha alongside acupuncture, explained before your session.', '刮痧', '搭配針灸的刮痧，治療前先說明。'),
        ('Wellness visits', '日常養生'): ('Facial rejuvenation', 'Facial acupuncture, explained before your session.', '臉部回春', '臉部針灸，治療前先說明。'),
    },
    'china-spring-acupuncture-herbal-medicine-madison': {
        ('Pain and sports care', '痠痛與運動傷害'): ('Moxibustion', 'Warming moxibustion alongside acupuncture, explained before your session.', '艾灸', '搭配針灸的溫灸，治療前先說明。'),
        ('Wellness visits', '日常養生'): ('Cosmetic acupuncture', 'Facial acupuncture, explained before your session.', '美容針灸', '臉部針灸，治療前先說明。'),
    },
    'dr-wang-s-acupuncture-clinic-fitchburg': {
        ('Pain and sports care', '痠痛與運動傷害'): ('Gua sha', 'Gua sha alongside acupuncture, explained before your session.', '刮痧', '搭配針灸的刮痧，治療前先說明。'),
        ('Wellness visits', '日常養生'): None,
    },
}
TEXT = {'yangming-acupuncture-louisville': {'en': [('Often combined with acupuncture or massage during the same visit.', 'Often combined with acupuncture during the same visit.')], 'zh-TW': [('常和針灸或推拿安排在同一次療程。', '常和針灸安排在同一次療程。')]}, 'tcl-acupuncture-wellness-center-pittsburgh': {'en': [('Often combined with acupuncture or massage during the same visit.', 'Often combined with acupuncture during the same visit.')], 'zh-TW': [('常和針灸或推拿安排在同一次療程。', '常和針灸安排在同一次療程。')]}, 'acupuncture-herbal-wellness-center-louisville': {'zh-TW': [('常和針灸或推拿安排在同一次療程。', '常和針灸或按摩安排在同一次療程。')]}}
# 澳紐頁（12/5 查核部）：模板的保險說法是照美國寫的、Yelp 在澳紐少人用 → 改中性說法、只留 Google 地圖
AUNZ = ()
AUNZ_TEXT = {
    'en': [('Insurance card<small>If you have one, so we can check your coverage before your visit.</small>',
            'Health fund or claim details<small>If you have them, so we can tell you what you can claim.</small>'),
           ('Does insurance cover acupuncture?', 'Can I claim my visit?'),
           ('Some health plans cover acupuncture. Call us with the name of your plan and we will help you check.',
            'It depends on your cover. Call us before your visit and we will help you check what you can claim.')],
    'zh-TW': [('保險卡 Insurance card<small>有保險的話請帶來，方便我們先查詢給付範圍。</small>',
               '保險或理賠資料<small>有的話請帶來，方便我們告訴您可以申請哪些給付。</small>'),
              ('保險有給付針灸嗎？', '看診可以申請保險給付嗎？'),
              ('有些保險計畫有給付針灸。請來電告訴我們計畫名稱，我們幫您查詢。', '要看您的保險內容。看診前請來電，我們幫您確認可以申請哪些給付。')],
    'zh-CN': [('保险卡 Insurance card<small>有保险的话请带来，方便我们先查询保险覆盖范围。</small>',
               '保险或理赔资料<small>有的话请带来，方便我们告诉您可以申请哪些报销。</small>'),
              ('保险涵盖针灸吗？', '看诊可以申请保险报销吗？'),
              ('有些保险计划涵盖针灸。请来电告诉我们计划名称，我们帮您查询。', '要看您的保险内容。看诊前请来电，我们帮您确认可以申请哪些报销。')],
}
REVIEWS = re.compile(r'        <div><h3>[^<]*(?:Reviews|評價|评价)[^<]*</h3><p>.*?</p></div>\n')  # AHPRA：澳洲醫療廣告不放病患評價（12/5 審查部）
YELP = re.compile(r'(?: and |、|和 ?|及 ?)?<a href="https://www\.yelp\.com/[^"]*"[^>]*>Yelp</a>')
# 中文說明誤帶進名單的內部備註（12/5 審查部）：把「內部：」到句尾整段拿掉
LEAK = re.compile(r'(?:／\s*)?[內内]部：[^<"。]*')
CONSULTING = {}
_UNUSED = {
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
        if slug in AUNZ:
            body = YELP.sub('', body)
            body = REVIEWS.sub('', body)
            for a, c in AUNZ_TEXT[lang]:
                if a not in body:
                    sys.exit(f'{slug} {lang}: 找不到 {a[:30]!r}')
                body = body.replace(a, c)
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


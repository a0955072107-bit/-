"""第 13 批（L0154～L0163）預覽的服務卡修正：讓服務卡、標題、常見問題跟對方網站實際列的服務一致。
用法：python3 scripts/demo/fixes/batch13-services.py [slug ...]   （不給 slug 就全部；只改 demos/ 底下這批的資料夾）
重跑 make-demo 會蓋掉這些修改，重跑後要再跑一次本腳本。
各家服務的出處（12/5 查）：
- L0154 Baldwin Louie：官網 Services 列 crowns/veneers、cleanings & exams、root canals、dentures、digital X-rays、whitening、implant restoration、tooth colored fillings
- L0155 Dream Dental：官網列 implants、Invisalign、gum grafts、crowns & bridges、veneers、root canals、whitening、pediatric dentistry 等
- L0157 Jessica Liu：官網列 auto、property（home、renters…）、business、health（含 ACA）、life → 底稿 6 張卡裡的「保單健檢」官網沒有，
  12/5 審查部：拿掉，只留 5 張；人壽卡不寫 term and permanent
- L0158 C.H. Wong：官網列 auto、home、commercial、life & health（12/5 審查部：拿掉「保單健檢」）
- L0159 Lin Law Group：immigration、personal injury、business、family（12/5 查核部已核對官網）；
  另外中文頁尾「過去的案件結果不保證類似的結果」改成「不代表未來會有類似結果」
- L0161 J. Michael Su：官網 Services 列 fillings、root canals、crowns、bridges、teeth whitening
- L0162 ACU4U：官網列 acupuncture、herbal medicine、cupping、tui-na → 拿掉底稿的「痠痛與運動傷害」「日常養生」
- （L0156 Wang、L0160 Christy、L0163 AQure 12/5 查核後不寄，預覽已刪；L0158 C.H. Wong、L0162 ACU4U 12/5 Google 評論不到 20 則，預覽已刪，腳本會略過）
- L0154 Baldwin Louie、L0159 Lin Law 的中文名查不到官網出處，leads.csv 店名改成只有英文，預覽中文頁標題也是英文名
"""
import pathlib, re, sys
import opencc

ROOT = pathlib.Path(__file__).resolve().parents[3]
TW2SP = opencc.OpenCC('tw2sp')

# ---- clinic (dental) cards: (old en h3, old zh-TW h3) -> (new en h3, new en p, new zh-TW h3, new zh-TW p) or None = remove card
ROOT_CANAL = ('Root canals', 'Root canal treatment to save a tooth with a damaged nerve, with each step explained.',
              '根管治療', '神經受損的牙齒用根管治療保留下來，每個步驟都先說明。')
CLINIC = {
    'baldwin-louie-dds-san-francisco': {
        ('Children’s dentistry', '兒童牙科'): ROOT_CANAL,
        ('Fillings and crowns', '補牙與牙冠'): ('Tooth-colored fillings', 'Repairing cavities with fillings that match the color of your teeth.',
                                            '牙色補牙', '用和牙齒顏色相近的材料補蛀牙。'),
        ('Implants', '植牙'): ('Implant crowns', 'Crowns and other restorations placed on dental implants.',
                             '植牙假牙', '在植體上製作牙冠等假牙。'),
        ('Orthodontics', '矯正'): ('Crowns and veneers', 'Crowns and veneers for damaged or worn teeth, with your options explained first.',
                                 '牙冠與貼片', '牙齒受損或磨損時的牙冠和貼片，先說明各種做法。'),
    },
    'dream-dental-san-francisco': {
        ('Fillings and crowns', '補牙與牙冠'): ('Crowns and bridges', 'Crowns for damaged teeth and bridges to replace missing ones, with your options explained first.',
                                            '牙冠與牙橋', '牙冠修復受損的牙齒，牙橋補上缺牙，先說明各種做法。'),
        ('Orthodontics', '矯正'): ('Invisalign', 'Consultations for Invisalign clear aligners for teens and adults.',
                                 '隱適美 Invisalign', '青少年和成人的隱適美透明牙套諮詢。'),
        ('Whitening', '美白'): ('Gum grafts', 'Gum grafting for receding gums, after an exam of your gums.',
                              '牙齦移植', '牙齦萎縮時的牙齦移植，先檢查牙齦再說明。'),
    },
    'j-michael-su-dds-sugar-land': {
        ('Children’s dentistry', '兒童牙科'): ROOT_CANAL,
        ('Fillings and crowns', '補牙與牙冠'): ('Fillings', 'Tooth-colored and traditional fillings, with your options explained first.',
                                            '補牙', '牙色和傳統材料的補牙，先說明各種做法。'),
        ('Implants', '植牙'): ('Bridges', 'Bridges to replace missing teeth, with your options explained first.',
                             '牙橋', '用牙橋補上缺牙，先說明各種做法。'),
        ('Orthodontics', '矯正'): ('Crowns', 'Crowns to protect and repair damaged teeth.',
                                 '牙冠', '保護和修復受損的牙齒。'),
    },
    'acu4u-acupuncture-sugar-land': {
        ('Pain and sports care', '痠痛與運動傷害'): None,
        ('Wellness visits', '日常養生'): None,
    },
}
# other text on the orthodontist page
TEXT = {
    'lin-law-group-las-vegas': {
        'zh-TW': [('過去的案件結果不保證類似的結果', '過去的案件結果不代表未來會有類似結果')],
    },
}

# ---- consulting (law / insurance) cards: list of (en h3, en p, zh-TW h3, zh-TW p); replaces all cards in order
CONSULTING = {
    'jessica-liu-insurance-san-francisco': [
        ('Auto insurance', 'Coverage for your cars and the drivers in your family, with your options explained clearly.', '汽車保險', '保障您的車和家中的駕駛人，把可選的方案說明清楚。'),
        ('Home and renters insurance', 'Protection for your house or apartment and the things inside it.', '房屋與租屋保險', '保障您的房子或公寓，以及屋裡的物品。'),
        ('Life insurance', 'Life insurance options to help protect your family.', '人壽保險', '人壽保險方案，替家人多一份保障。'),
        ('Health insurance', 'Help comparing individual and family health plans, including Marketplace plans.', '健康保險', '協助比較個人與家庭的健康保險方案，包括 Marketplace 方案。'),
        ('Business insurance', 'General liability, commercial property and workers’ compensation for small businesses.', '商業保險', '小型企業的一般責任險、商業財產險和員工工傷險。'),
    ],
    'ch-wong-insurance-las-vegas': [
        ('Auto insurance', 'Coverage for your cars and the drivers in your family, with your options explained clearly.', '汽車保險', '保障您的車和家中的駕駛人，把可選的方案說明清楚。'),
        ('Home insurance', 'Protection for your house and the things inside it.', '房屋保險', '保障您的房子和屋裡的物品。'),
        ('Commercial insurance', 'Coverage for small businesses and other commercial ventures.', '商業保險', '小型企業和其他商業經營的保險。'),
        ('Life insurance', 'Life insurance options to help protect your family.', '人壽保險', '人壽保險方案，替家人多一份保障。'),
        ('Health insurance', 'Health insurance options for you and your family.', '健康保險', '個人與家庭的健康保險方案。'),
    ],
    'lin-law-group-las-vegas': [
        ('Immigration', 'Visa, green card and citizenship questions.', '移民', '簽證、綠卡和入籍相關問題。'),
        ('Personal injury', 'Injuries from car accidents and other incidents.', '人身傷害', '車禍和其他意外造成的傷害。'),
        ('Business law', 'Legal questions about starting and running a business.', '商業法律', '開公司和經營生意的法律問題。'),
        ('Family law', 'Divorce, custody and other family matters.', '家事法', '離婚、監護權和其他家庭事務。'),
        ('Consultations', 'Talk with an attorney about your situation and your options.', '諮詢預約', '和律師談談您的狀況，以及可以怎麼做。'),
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
        p.write_text(head + '</style>' + body, encoding='utf-8')
    print(f'✓ {slug}')


if __name__ == '__main__':
    for s in (sys.argv[1:] or list(CLINIC) + list(CONSULTING)):
        if not (ROOT / 'demos' / s).is_dir():
            print(f'- {s}：預覽已刪（12/5 評論不到 20 則，不寄），略過')
            continue
        fix(s)

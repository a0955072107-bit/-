"""第 13 批（L0154～L0163）預覽的服務卡修正：讓服務卡、標題、常見問題跟對方網站實際列的服務一致。
用法：python3 scripts/demo/fixes/batch13-services.py [slug ...]   （不給 slug 就全部；只改 demos/ 底下這批的資料夾）
重跑 make-demo 會蓋掉這些修改，重跑後要再跑一次本腳本。
各家服務的出處（12/5 查）：
- L0154 Baldwin Louie：官網 Services 列 crowns/veneers、cleanings & exams、root canals、dentures、digital X-rays、whitening、implant restoration、tooth colored fillings
- L0155 Dream Dental：官網列 implants、Invisalign、gum grafts、crowns & bridges、veneers、root canals、whitening、pediatric dentistry 等
- L0156 Wang Insurance：官網列 business insurance、employee benefits、private clients（home、car）、各產業保險
- L0157 Jessica Liu：官網列 auto、property（home、renters…）、business、health（含 ACA）、life → 底稿的保險卡本來就一致，不改
- L0158 C.H. Wong：官網列 auto、home、commercial、life & health
- L0159 Lin Law Group：官網擋自動程式，照名單：immigration、personal injury、business、family（寄前請使用者在官網看一下）
- L0160 Christy Orthodontics：官網擋自動程式，照名單：traditional braces、clear braces、clear aligners、免費初診諮詢（寄前請使用者看一下）
- L0161 J. Michael Su：官網 Services 列 fillings、root canals、crowns、bridges、teeth whitening
- L0162 ACU4U、L0163 AQure：針灸、中藥、拔罐、推拿，跟中醫底稿一致，不改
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
    'christy-orthodontics-sugar-land': {
        ('Checkups and cleanings', '檢查與洗牙'): ('Free first consultation', 'An exam and a talk about your options before you decide on treatment.',
                                               '免費初診諮詢', '先檢查、說明可以怎麼做，您再決定要不要開始。'),
        ('Children’s dentistry', '兒童牙科'): ('Traditional braces', 'Metal brackets and wires, with the treatment plan explained first.',
                                           '傳統矯正器', '金屬矯正器，開始前先說明治療計畫。'),
        ('Fillings and crowns', '補牙與牙冠'): ('Clear braces', 'Tooth-colored brackets that are less noticeable than metal ones.',
                                            '透明矯正器', '顏色接近牙齒的矯正器，比金屬的不明顯。'),
        ('Implants', '植牙'): ('Clear aligners', 'Removable clear trays that move teeth step by step.',
                             '隱形牙套', '可以拿下來的透明牙套，一步一步移動牙齒。'),
        ('Orthodontics', '矯正'): None,
        ('Whitening', '美白'): None,
    },
}
# other text on the orthodontist page
TEXT = {
    'christy-orthodontics-sugar-land': {
        'en': [
            ('| Dentist in Sugar Land, TX', '| Orthodontist in Sugar Land, TX'),
            ('is a dental office in Sugar Land', 'is an orthodontic office in Sugar Land'),
            ('<summary>How often should I have a cleaning?</summary>\n          <p>Many adults come in every six months. Your dentist will recommend a schedule based on your exam.</p>',
             '<summary>How long does treatment take?</summary>\n          <p>It depends on your teeth and the option you choose. We explain the expected timeline at your consultation.</p>'),
            ('<summary>When should my child first see a dentist?</summary>\n          <p>The American Dental Association suggests a first visit by age one, or within six months of the first tooth.</p>',
             '<summary>When should my child first see an orthodontist?</summary>\n          <p>The American Association of Orthodontists suggests a first orthodontic check by age 7.</p>'),
        ],
        'zh-TW': [
            ('糖城牙醫診所 Dentist', '糖城牙齒矯正診所 Orthodontist'),
            ('糖城牙醫診所', '糖城牙齒矯正診所'),
            ('的牙醫診所。', '的牙齒矯正診所。'),
            ('糖城的牙醫診所，洗牙、檢查或有任何問題，歡迎來電預約。', '糖城的牙齒矯正診所，傳統矯正器、透明矯正器和隱形牙套，歡迎來電預約諮詢。'),
            ('<summary>多久洗一次牙比較好？</summary>\n          <p>很多成人每六個月洗一次。醫師會依檢查結果建議適合您的頻率。</p>',
             '<summary>矯正要多久？</summary>\n          <p>要看牙齒狀況和您選的方式，諮詢時會先說明大概需要多久。</p>'),
            ('<summary>小朋友幾歲開始看牙醫？</summary>\n          <p>美國牙醫協會（ADA）建議在一歲前，或長出第一顆牙後六個月內第一次看牙醫。</p>',
             '<summary>小朋友幾歲可以做矯正檢查？</summary>\n          <p>美國齒顎矯正學會（AAO）建議 7 歲前做第一次矯正檢查。</p>'),
        ],
    },
}

# ---- consulting (law / insurance) cards: list of (en h3, en p, zh-TW h3, zh-TW p); replaces all cards in order
CONSULTING = {
    'wang-insurance-san-francisco': [
        ('Business insurance', 'Coverage planned around your business and the risks it faces.', '商業保險', '依您的生意和風險規劃保障。'),
        ('Employee benefits', 'Benefit plans for your team, set up and reviewed with you.', '員工福利', '幫您規劃和檢視團隊的福利方案。'),
        ('Industry coverage', 'Insurance for restaurants, retail, real estate, nonprofits and technology companies.', '產業保險', '餐飲、零售、房地產、非營利組織和科技公司的保險。'),
        ('Auto insurance', 'Coverage for your cars and the drivers in your family, with your options explained clearly.', '汽車保險', '保障您的車和家中的駕駛人，把可選的方案說明清楚。'),
        ('Home insurance', 'Protection for your home and the things inside it.', '房屋保險', '保障您的房子和屋裡的物品。'),
        ('Policy review', 'We look at your coverage again when your business or your life changes.', '保單健檢', '生意或生活有變化時，再一起檢視保障。'),
    ],
    'ch-wong-insurance-las-vegas': [
        ('Auto insurance', 'Coverage for your cars and the drivers in your family, with your options explained clearly.', '汽車保險', '保障您的車和家中的駕駛人，把可選的方案說明清楚。'),
        ('Home insurance', 'Protection for your house and the things inside it.', '房屋保險', '保障您的房子和屋裡的物品。'),
        ('Commercial insurance', 'Coverage for small businesses and other commercial ventures.', '商業保險', '小型企業和其他商業經營的保險。'),
        ('Life insurance', 'Life insurance options to help protect your family.', '人壽保險', '人壽保險方案，替家人多一份保障。'),
        ('Health insurance', 'Health insurance options for you and your family.', '健康保險', '個人與家庭的健康保險方案。'),
        ('Policy review', 'Bring the policies you already have and we can go over what they cover.', '保單健檢', '帶著您現有的保單來，我們可以一起看看保障了哪些項目。'),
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
        fix(s)

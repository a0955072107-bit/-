"""Gu's Acupressure Massage (L0151): owner is a massage therapist, not an acupuncturist.
Turn the clinic/tcm preview into a massage-studio preview: no acupuncture, herbs, medicine, patients."""
import re, sys, pathlib, opencc
D = pathlib.Path(sys.argv[1])
TW2SP = opencc.OpenCC('tw2sp')
EN = [
 ('Acupuncture and Chinese Medicine in Houston', 'Tui Na and Acupressure Massage in Houston'),
 ('is a Chinese medicine and acupuncture clinic in', 'is a Tui Na and acupressure massage studio in'),
 ('"MedicalClinic"', '"HealthAndBeautyBusiness"'),
 ('Illustration of a bright, calm treatment room', 'Illustration of a bright, calm massage room'),
 ('Sample list: we will match these cards to the services your office actually offers.', 'Sample list: we will match these cards to the services you actually offer.'),
 ('<h3>Acupuncture</h3>\n        <p>Treatment planned after a consultation about your health and goals.</p>',
  '<h3>Tui Na massage</h3>\n        <p>Chinese bodywork with pressing, kneading and rolling techniques for tight muscles.</p>'),
 ('<h3>Chinese herbal medicine</h3>\n        <p>Herbal formulas chosen for you, with clear instructions on how to take them.</p>',
  '<h3>Acupressure massage</h3>\n        <p>Firm, steady pressure on points along the body, adjusted to what feels right for you.</p>'),
 ('Often combined with acupuncture or massage during the same visit.', 'Often added to a massage during the same visit.'),
 ('<h3>Tui na massage</h3>\n        <p>Chinese therapeutic massage for tight muscles and stiff joints.</p>',
  '<h3>Neck and shoulders</h3>\n        <p>Focused time on the neck, shoulders and upper back.</p>'),
 ('<h3>Pain and sports care</h3>\n        <p>Care for back, neck and shoulder discomfort as part of a treatment plan.</p>',
  '<h3>Back and legs</h3>\n        <p>Work on the lower back, hips and legs after long days of sitting or standing.</p>'),
 ('<h3>Wellness visits</h3>\n        <p>Advice on sleep, diet and daily habits from a Chinese medicine view.</p>',
  '<h3>Full-body sessions</h3>\n        <p>Tui Na, acupressure and cupping combined in one longer visit.</p>'),
 ('<li><div>Insurance card<small>If you have one, so we can check your coverage before your visit.</small></div></li>\n', ''),
 ('<li><div>Photo ID<small>A parent or guardian should come with children.</small></div></li>',
  '<li><div>Comfortable clothes<small>Loose clothing makes it easier to relax during the massage.</small></div></li>'),
 ('<li><div>A list of current medications<small>Including blood thinners, supplements and herbal products.</small></div></li>',
  '<li><div>Areas you want us to focus on<small>For example your neck, shoulders or lower back.</small></div></li>'),
 ('<li><div>Medical history and allergies<small>Heart conditions, diabetes, pregnancy or drug allergies.</small></div></li>',
  '<li><div>Anything we should know<small>Recent injuries or surgery, pregnancy, or skin that is sensitive to pressure.</small></div></li>'),
 ('<li><div>Arrive 10 minutes early<small>To fill in a new patient form.</small></div></li>',
  '<li><div>Arrive a few minutes early<small>So your session can start on time.</small></div></li>'),
 ('<summary>Does insurance cover acupuncture?</summary>\n          <p>Some health plans cover acupuncture. Call us with the name of your plan and we will help you check.</p>',
  '<summary>How long is a session?</summary>\n          <p>Sessions come in different lengths. Call us and we will help you choose one.</p>'),
 ('Loose, comfortable clothing that can be rolled up to the knee and elbow.', 'Loose, comfortable clothing.'),
 ('<summary>How many visits will I need?</summary>\n          <p>It depends on your condition and how you respond. We talk about a plan after your first consultation.</p>',
  '<summary>How hard is the pressure?</summary>\n          <p>Tell us how it feels at any time, and we will make it lighter or firmer.</p>'),
 ('<summary>Can I keep taking my regular medication?</summary>\n          <p>Tell us everything you take, including supplements, and keep following your doctor’s advice.</p>',
  '<summary>Is massage OK if I have a health condition?</summary>\n          <p>Please tell us before your session. If you are not sure, check with your doctor first.</p>'),
 ('Read what patients say on', 'Read what customers say on'),
 ('Call our front desk during office hours.', 'Call us during opening hours.'),
 ('Information on this site is for general reference only. Treatment depends on your provider’s assessment.',
  'Information on this site is for general reference only. Massage is not a substitute for medical care.'),
 ('Office hours', 'Opening hours'), ('office hours', 'opening hours'),
]
TW = [
 ('休士頓中醫針灸 Acupuncture', '休士頓推拿與穴位按摩'), ('休士頓中醫針灸', '休士頓推拿與穴位按摩'),
 ('的中醫針灸診所', '的推拿與穴位按摩店'), ('"MedicalClinic"', '"HealthAndBeautyBusiness"'),
 ('明亮安靜的診間插圖', '明亮安靜的按摩室插圖'),
 ('正式網站會換成貴診所實際提供的項目', '正式網站會換成貴店實際提供的項目'),
 ('<h3>針灸</h3>\n        <p>先問診了解身體狀況，再安排適合的療程。</p>', '<h3>推拿</h3>\n        <p>用按、揉、滾等手法，放鬆緊繃的肌肉。</p>'),
 ('<h3>中藥調理</h3>\n        <p>依個人體質開立處方，並清楚說明服用方式。</p>', '<h3>穴位按摩</h3>\n        <p>沿著身體穴位穩定按壓，力道依您的感覺調整。</p>'),
 ('常和針灸或推拿安排在同一次療程。', '可以和推拿安排在同一次。'),
 ('<h3>推拿</h3>\n        <p>舒緩肌肉緊繃和關節僵硬。</p>', '<h3>肩頸</h3>\n        <p>集中放鬆脖子、肩膀和上背。</p>'),
 ('<h3>痠痛與運動傷害</h3>\n        <p>腰背、肩頸不適，納入整體療程一起照顧。</p>', '<h3>腰背與腿部</h3>\n        <p>久坐久站之後，放鬆下背、臀部和腿。</p>'),
 ('<h3>日常養生</h3>\n        <p>從中醫角度給睡眠、飲食和作息的建議。</p>', '<h3>全身</h3>\n        <p>推拿、穴位按摩和拔罐，安排在一次較長的時段。</p>'),
 ('<li><div>保險卡 Insurance card<small>有保險的話請帶來，方便我們先查詢給付範圍。</small></div></li>\n', ''),
 ('<li><div>有照片的證件 Photo ID<small>小朋友請由家長或監護人陪同。</small></div></li>', '<li><div>穿舒適的衣服<small>寬鬆的衣服比較容易放鬆。</small></div></li>'),
 ('<li><div>目前服用的藥物清單<small>包括抗凝血藥、保健食品和中草藥。</small></div></li>', '<li><div>想加強的部位<small>例如脖子、肩膀或下背。</small></div></li>'),
 ('<li><div>病史與過敏紀錄<small>心臟病、糖尿病、懷孕或藥物過敏。</small></div></li>', '<li><div>需要先讓我們知道的事<small>最近受傷或開刀、懷孕，或皮膚怕壓。</small></div></li>'),
 ('<li><div>提早 10 分鐘到<small>填寫新病人表格（new patient form）。</small></div></li>', '<li><div>提早幾分鐘到<small>時間到就能準時開始。</small></div></li>'),
 ('<summary>保險有給付針灸嗎？</summary>\n          <p>有些保險計畫有給付針灸。請來電告訴我們計畫名稱，我們幫您查詢。</p>', '<summary>一次多久？</summary>\n          <p>有不同長度的時段，來電時我們幫您選。</p>'),
 ('<summary>看診要穿什麼？</summary>\n          <p>請穿寬鬆舒適、袖子和褲管可以捲起來的衣服。</p>', '<summary>要穿什麼？</summary>\n          <p>寬鬆舒適的衣服就可以。</p>'),
 ('<summary>需要來幾次？</summary>\n          <p>要看身體狀況和療程反應，第一次問診後會跟您討論療程安排。</p>', '<summary>力道會不會太重？</summary>\n          <p>隨時告訴我們感覺，我們會調輕或調重。</p>'),
 ('<summary>可以繼續吃平常的藥嗎？</summary>\n          <p>請告訴我們您正在服用的所有藥物和保健食品，並繼續遵照您醫師的指示。</p>', '<summary>有健康狀況可以按摩嗎？</summary>\n          <p>請在開始前告訴我們；不確定的話，請先問您的醫師。</p>'),
 ('範例：這裡可以放貴診所的微信號或 QR Code。', '範例：這裡可以放貴店的微信號或 QR Code。'),
 ('看診時間內歡迎來電，櫃台會為您安排。', '營業時間內歡迎來電預約。'),
 ('本網站內容僅供參考，實際治療以執業醫療人員評估為準。', '本網站內容僅供參考；按摩不能取代醫療。'),
 ('初診須知與常見問題', '第一次來與常見問題'), ('第一次來看診？先準備好這些，看診會更順利。', '第一次來？先看看這些，會更順利。'),
 ('初診須知', '第一次來'), ('每天看診', '每天營業'), ('今日看診', '今日營業'), ('看診時間', '營業時間'),
 ('稍後開診', '稍後開門'), ('看診中', '營業中'), ('<b>看診</b>', '<b>營業</b>'), ('今天休診', '今天公休'), ('休診', '公休'),
]
CN = [(TW2SP.convert(a), TW2SP.convert(b)) for a, b in TW]
for lang, reps in (('en', EN), ('zh-TW', TW), ('zh-CN', CN)):
    p = D / lang / 'index.html'
    t = p.read_text(encoding='utf-8')
    head, body = t.split('</style>', 1)
    for a, b in reps:
        if a not in head + body:
            print(f'{lang}: not found: {a[:60]!r}')
        head, body = head.replace(a, b), body.replace(a, b)
    p.write_text(head + '</style>' + body, encoding='utf-8')
# (also applied afterwards: needle icon swapped for the hand icon, and `.img-hero::after { display: none; }` to hide the medical cross)

# ---- 12/1 審查部修正（第 2 段）：「病人」改「客人」、刪掉牙科／中醫用的原始碼註解、隱藏主圖殘留的牙齒輪廓 ----
# 用法：python3 scripts/demo/fixes/gu-acupressure.py demos/gu-s-acupressure-massage-houston
# 這個預覽是手動改的，不要重跑 make-demo（重跑會蓋掉所有修改；真的重跑了就再跑一次本腳本）。
HEAD_COMMENT = re.compile(r'<!-- (?:Demo base page|示範用底稿|示范用底稿).*?-->', re.S)
FIX2 = {
 'en': [
  ('/* Centered tooth outline and cross motif */\n', ''),
  ('/* ---------- Our dentists ---------- */', '/* ---------- Team (unused) ---------- */'),
  (' for a different specialty try medical blue #1d4ed8 */', ' */'),
  ('/* Replace with a photo: .img-hero { background: url(images/clinic.jpg) center/cover; } */\n', '/* Replace with a photo: .img-hero { background: url(images/studio.jpg) center/cover; } */\n'),
  ('/* Replace with a photo: .img-doc1 { background: url(images/doctor-1.jpg) center/cover; } (same for .img-doc2 and .img-doc3) */\n', ''),
  ('/* L0151: massage studio, no medical cross */', ''),
 ],
 'zh-TW': [
  ('看看病人的評價', '看看客人的評價'),
  ('/* 置中的牙齒曲線與十字圖樣 */\n', ''),
  ('/* ---------- 醫師團隊 ---------- */', '/* ---------- 團隊（未使用） ---------- */'),
  ('/* ---------- 診療項目 ---------- */', '/* ---------- 服務項目 ---------- */'),
  ('/* ---------- 門診時間表 ---------- */', '/* ---------- 營業時間表 ---------- */'),
  ('/* ---------- 就診須知 + 常見問題 ---------- */', '/* ---------- 第一次來 + 常見問題 ---------- */'),
  ('，換科別可改成醫療藍 #1d4ed8 */', ' */'),
  ('/* 換成照片：.img-hero { background: url(images/clinic.jpg) center/cover; } */\n', '/* 換成照片：.img-hero { background: url(images/studio.jpg) center/cover; } */\n'),
  ('/* 換成照片：.img-doc1 { background: url(images/doctor-1.jpg) center/cover; }（.img-doc2、.img-doc3 同理） */\n', ''),
  ('/* L0151: massage studio, no medical cross */', ''),
 ],
}
FIX2['zh-CN'] = [(TW2SP.convert(a), TW2SP.convert(b)) for a, b in FIX2['zh-TW']]
NEW_HEAD = {
 'en': '<!-- Free preview made by Polyglot Pages for Gu\'s Acupressure Massage. Edited by hand (scripts/demo/fixes/gu-acupressure.py); do not regenerate with make-demo. -->',
 'zh-TW': '<!-- Polyglot Pages 幫顧氏經絡推拿做的免費預覽。內容是手動修改的（scripts/demo/fixes/gu-acupressure.py），不要用 make-demo 重新產生。 -->',
}
NEW_HEAD['zh-CN'] = TW2SP.convert(NEW_HEAD['zh-TW'])
HIDE = '.img-hero::before, .img-hero::after { display: none; }'
for lang, reps in FIX2.items():
    p = D / lang / 'index.html'
    t = p.read_text(encoding='utf-8')
    t = HEAD_COMMENT.sub(lambda m: NEW_HEAD[lang], t, count=1)
    for a, b in reps:
        if a not in t:
            print(f'{lang}: not found (fix 2): {a[:60]!r}')
        t = t.replace(a, b)
    t = re.sub(r'(?m)^\.img-hero::after \{ display: none; \} ?$', HIDE, t)
    if HIDE not in t:
        t = t.replace('</style>', HIDE + '\n</style>', 1)
    p.write_text(t, encoding='utf-8')

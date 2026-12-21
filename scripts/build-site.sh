#!/usr/bin/env bash
# 建置 GitHub Pages 線上 Demo 到 _site/，結構和買家拿到的 zip 一樣：
#   _site/templates/<款式>/{en,zh-TW,zh-CN}/index.html，加上語言入口與三語展示頁
#   網站根目錄是 Polyglot Pages 官網：site/ → _site/（index.html 英文、zh-TW/、zh-CN/、img/）
#   用法：bash scripts/build-site.sh
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf _site && mkdir -p _site/templates
# 官網（根目錄）：site/ 整個複製過去；簡體版由 scripts/make-home-zh-cn.py 產生後 commit
cp -R site/. _site/
python3 - <<'PY'
import pathlib, re, shutil, subprocess
T = pathlib.Path('templates'); S = pathlib.Path('_site/templates')
skip = {'en', 'zh-CN', 'ja', 'es', '_docs', 'motion', 'luxe'}
slugs = [p.name for p in T.iterdir() if p.is_dir() and p.name not in skip and (p / 'index.html').exists()]
for group in ('motion', 'luxe'):
    if (T / group).exists():
        slugs += [f'{group}/{p.name}' for p in (T / group).iterdir() if (p / 'index.html').exists()]
for s in slugs:
    for lang, src in (('zh-TW', T / s), ('en', T / 'en' / s), ('zh-CN', T / 'zh-CN' / s), ('ja', T / 'ja' / s), ('es', T / 'es' / s)):
        f = src / 'index.html'
        if f.exists():
            d = S / s / lang; d.mkdir(parents=True, exist_ok=True); shutil.copy(f, d / 'index.html')
    subprocess.run(['python3', 'scripts/lang-index.py', str(S / s)], check=True)
# 線上預覽專用照片：previews/<款式>/ → _site/templates/<款式>/_preview/，各語言頁加上樣式與說明（商品 zip 不含）
P = pathlib.Path('previews')
NOTE = {'zh-TW': '本頁為模板示意：店名、人物、評價、數據與照片皆為虛構，可換成店家自己的資料與照片（模板檔案不含照片）。',
        'zh-CN': '本页为模板示意：店名、人物、评价、数据与照片均为虚构，可换成店家自己的资料与照片（模板文件不含照片）。',
        'en': 'Template preview: all business names, people, reviews, figures and photos are fictional. Replace them with your own details and photos (photos are not included in the template files).',
        'ja': 'テンプレートのサンプルです。店名・人物・口コミ・数値・写真はすべて架空のものです。お店の情報と写真に差し替えてご利用ください（テンプレートには写真は含まれません）。',
        'es': 'Vista previa de plantilla: los nombres, personas, reseñas, cifras y fotos son ficticios. Reemplázalos por los datos y fotos de tu negocio (la plantilla no incluye fotos).'}
for s in slugs:
    if not (P / s / 'photos.css').exists():
        continue
    shutil.copytree(P / s, S / s / '_preview', dirs_exist_ok=True)
    shutil.copy(P / 'preview-note.css', S / s / '_preview' / 'preview-note.css')
    for lang, note in NOTE.items():
        f = S / s / lang / 'index.html'
        if not f.exists():
            continue
        h = f.read_text(encoding='utf-8')
        h = h.replace('</head>', '<link rel="stylesheet" href="../_preview/photos.css">\n<link rel="stylesheet" href="../_preview/preview-note.css">\n</head>', 1)
        i = h.rfind('</body>')
        h = h[:i] + f'<p class="preview-note">{note}</p>\n' + h[i:]
        f.write_text(h, encoding='utf-8')
    print('✓ 預覽照片', s)
# 展示頁：連結改成新結構
def fix(text, prefix, lang):
    return re.sub(r"href: '([a-z0-9/-]+)/'", lambda m: f"href: '{prefix}{m.group(1)}/{lang}/'", text)
zh = (T / 'index.html').read_text(encoding='utf-8')
(S / 'index.html').write_text(fix(zh, '', 'zh-TW'), encoding='utf-8')
en = (T / 'en' / 'index.html').read_text(encoding='utf-8')
(S / 'en').mkdir(exist_ok=True); (S / 'en' / 'index.html').write_text(fix(en, '../', 'en'), encoding='utf-8')
try:
    import opencc
    cn = opencc.OpenCC('tw2sp').convert(zh).replace('lang="zh-Hant"', 'lang="zh-Hans"').replace('Noto+Sans+TC', 'Noto+Sans+SC').replace('"Noto Sans TC"', '"Noto Sans SC"')
    cn = cn.replace('href="en/"', 'href="../en/"')
    cn = cn.replace('rel="canonical" href="https://polyglotpages.github.io/templates/"', 'rel="canonical" href="https://polyglotpages.github.io/templates/zh-CN/"')
    cn = cn.replace('property="og:url" content="https://polyglotpages.github.io/templates/"', 'property="og:url" content="https://polyglotpages.github.io/templates/zh-CN/"')
    cn = cn.replace('img/dental-zh-TW.webp', 'img/dental-zh-CN.webp')
    (S / 'zh-CN').mkdir(exist_ok=True); (S / 'zh-CN' / 'index.html').write_text(fix(cn, '../', 'zh-CN'), encoding='utf-8')
except ImportError:
    print('（沒有安裝 opencc，略過簡體展示頁）')
print('✓', len(slugs), '款')
PY
# 主動開發用的示範站：demos/<店> → _site/demo/<店>/（每頁都有 noindex，robots.txt 也擋掉 /demo/）
if [ -d demos ]; then
  mkdir -p _site/demo
  cp -R demos/. _site/demo/
  # 舊訊息裡有 /demos/ 的連結（11/23 寫錯），兩個路徑都放，避免連結失效
  mkdir -p _site/demos && cp -R demos/. _site/demos/
  echo "✓ 示範站 $(find demos -mindepth 1 -maxdepth 1 -type d | wc -l | tr -d ' ') 個 → _site/demo/"
  # 示範頁＋模板展示頁加上 GTM（與官網同一 container）：開發信預覽連結被打開時 GA4 看得到，
  # 分辨「沒打開」和「打開但沒回」。只注入建置產物，不改 demos/ 原始檔；
  # 已有 GTM 的頁面（新產生器產生的）跳過，不重複注入。
  python3 - <<'PY'
import pathlib
GTM_HEAD = """<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-NXKVXX2W');</script>
<!-- End Google Tag Manager -->
"""
GTM_BODY = """<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-NXKVXX2W"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
"""
n = 0
files = [f for base in ('_site/demo', '_site/demos') for f in pathlib.Path(base).rglob('*.html')]
# 模板展示頁三語版同樣注入（zh-CN 為建置產生頁，存在才處理）；只注入建置產物，不改 templates/ 原始檔
files += [pathlib.Path(p) for p in ('_site/templates/index.html', '_site/templates/en/index.html', '_site/templates/zh-CN/index.html')]
for f in files:
    if not f.exists():
        continue
    h = f.read_text(encoding='utf-8')
    if 'GTM-NXKVXX2W' in h:
        continue
    h = h.replace('<head>\n', '<head>\n' + GTM_HEAD, 1)
    h = h.replace('<body>\n', '<body>\n' + GTM_BODY, 1)
    f.write_text(h, encoding='utf-8')
    n += 1
print('✓ 示範頁＋模板展示頁 GTM 注入', n, '頁')
PY
fi
# Pinterest 批次上傳用的圖片：sales/pins/*.jpg → _site/pins/（Pinterest 依網址抓圖）
if [ -d sales/pins ]; then
  mkdir -p _site/pins && cp sales/pins/*.jpg _site/pins/
  echo "✓ Pinterest 圖 $(ls sales/pins/*.jpg | wc -l | tr -d ' ') 張 → _site/pins/"
fi
# Gumroad 封面（公開的宣傳圖，給擴充功能從網址抓）：sales/covers/en → _site/covers/
if [ -d sales/covers/en ]; then
  mkdir -p _site/covers && cp sales/covers/en/*.png _site/covers/
  echo "✓ 封面 $(ls sales/covers/en/*.png | wc -l | tr -d ' ') 張 → _site/covers/"
fi
# 營運後台（PWA）：admin/ → _site/admin/（noindex，robots.txt 也擋掉；使用者資料只存在瀏覽器）
if [ -d admin ]; then
  # 排程每次部署都重新產生（只用 Python 標準函式庫；讀 sales/ 的計畫文件）
  python3 scripts/admin/build-schedule.py
  mkdir -p _site/admin && cp -R admin/. _site/admin/
  echo "✓ 後台 → _site/admin/"
fi
# sitemap.xml：官網三語頁＋模板展示頁＋各款各語言預覽頁（不含 demo/admin/pins/covers 與語言入口轉址頁）
python3 - <<'PY'
import pathlib
from xml.sax.saxutils import escape
BASE = 'https://polyglotpages.github.io'
S = pathlib.Path('_site')
urls = ['/', '/zh-TW/', '/zh-CN/', '/dental-website/', '/tcm-website/', '/restaurant-website/', '/emergency-repair-website/', '/immigration-lawyer-website/', '/insurance-broker-website/', '/real-estate-agent-website/', '/medical-beauty-website/', '/tutoring-website/', '/templates/', '/templates/en/']
if (S / 'templates/zh-CN/index.html').exists():
    urls.append('/templates/zh-CN/')
langs = ('en', 'zh-TW', 'zh-CN', 'ja', 'es')
for f in sorted((S / 'templates').rglob('index.html')):
    parts = f.relative_to(S / 'templates').parts
    if len(parts) >= 3 and parts[-2] in langs:  # <slug>/<lang>/ 或 motion/<slug>/<lang>/（排除展示頁 en/、zh-CN/）
        urls.append('/templates/' + '/'.join(parts[:-1]) + '/')
def prio(u):
    if u == '/': return '1.0'
    if u in ('/zh-TW/', '/zh-CN/', '/templates/', '/templates/en/', '/templates/zh-CN/'): return '0.9'
    if u in ('/dental-website/', '/tcm-website/', '/restaurant-website/', '/emergency-repair-website/', '/immigration-lawyer-website/', '/insurance-broker-website/', '/real-estate-agent-website/', '/medical-beauty-website/', '/tutoring-website/'): return '0.8'
    return '0.7' if '/en/' in u else '0.6'
body = '\n'.join(f'  <url><loc>{escape(BASE + u)}</loc><priority>{prio(u)}</priority></url>' for u in urls)
(S / 'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '\n</urlset>\n',
    encoding='utf-8')
print('✓ sitemap.xml', len(urls), '個網址')
PY
printf 'User-agent: *\nDisallow: /demo/\nDisallow: /demos/\nDisallow: /admin/\nSitemap: https://polyglotpages.github.io/sitemap.xml\n' > _site/robots.txt
echo "✓ _site/ 建置完成"

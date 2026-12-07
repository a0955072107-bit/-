#!/usr/bin/env python3
"""產生後台「數據」頁的自動數字 admin/stats.json（每天由 .github/workflows/stats.yml 跑）。

自動來源：
  開發信寄出／回覆   sales/outreach/leads.csv 的 sent_date、reply_date（美國日期；不用金鑰）
  Gumroad 銷售       Gumroad API /v2/sales（要 repo secret GUMROAD_TOKEN；沒設就略過）
  YouTube 訂閱／觀看  頻道公開頁（或 YouTube Data API，有 secret YT_API_KEY 時優先）

YouTube 只給「累計」數字，每天存一筆到 admin/stats-history.json，每週觀看＝這週最後一筆 − 上週最後一筆。
Pinterest、TikTok、Substack、Gumroad 瀏覽沒有免審核的 API，仍在後台「紀錄」手動填。

隱私：輸出會公開在 GitHub Pages，只放每週加總數字，不放店名、買家、Email。
用法：python3 scripts/admin/build-stats.py（只用標準函式庫）
"""
import csv
import datetime as dt
import json
import os
import pathlib
import re
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'admin' / 'stats.json'
HIST = ROOT / 'admin' / 'stats-history.json'
LEADS = ROOT / 'sales' / 'outreach' / 'leads.csv'
START = dt.date(2026, 11, 23)                  # 第一個統計週（週一）
TPE = dt.timezone(dt.timedelta(hours=8))
YT_HANDLE = '@polyglotpagesstudio'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'

now = dt.datetime.now(TPE)
today = now.date()
us_today = (now - dt.timedelta(hours=16)).date()   # leads.csv 用美國日期


def monday(d):
    return d - dt.timedelta(days=d.weekday())


def week_of(s):
    try:
        return monday(dt.date.fromisoformat(s[:10])).isoformat()
    except ValueError:
        return None


weeks = {}


def row(w):
    return weeks.setdefault(w, {'week': w})


def bump(w, k, n=1):
    if w and w >= START.isoformat():
        r = row(w)
        r[k] = round(r.get(k, 0) + n, 2)


def get(url, headers=None, timeout=30):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.8', **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode('utf-8', 'replace')


sources = {}

# ---------- 開發信：寄出（不含還沒到寄出日的排程）、回覆 ----------
CONTACTED = ('sent', 'followup', 'replied', 'later', 'won', 'lost', 'optout')
n_sent = n_rep = 0
with open(LEADS, encoding='utf-8') as f:
    for r in csv.DictReader(f):
        sd, rd = (r.get('sent_date') or '').strip(), (r.get('reply_date') or '').strip()
        if (r.get('status') or '').strip() in CONTACTED and sd and sd <= us_today.isoformat():
            bump(week_of(sd), 'sent'); n_sent += 1
        if rd and rd <= us_today.isoformat():
            bump(week_of(rd), 'replied'); n_rep += 1
sources['leads'] = {'ok': True, 'note': f'寄出 {n_sent}、回覆 {n_rep}'}

# ---------- Gumroad 銷售 ----------
tok = os.environ.get('GUMROAD_TOKEN', '').strip()
if not tok:
    sources['gumroad'] = {'ok': False, 'note': '還沒設定 GUMROAD_TOKEN'}
else:
    try:
        n = 0
        q = {'access_token': tok, 'after': (START - dt.timedelta(days=1)).isoformat()}
        for _ in range(100):
            j = json.loads(get('https://api.gumroad.com/v2/sales?' + urllib.parse.urlencode(q)))
            if not j.get('success'):
                raise RuntimeError(j.get('message') or 'API 回傳失敗')
            for s in j.get('sales', []):
                if s.get('refunded') or s.get('chargedback') or s.get('is_gift_receiver_purchase'):
                    continue
                w = week_of(s.get('created_at') or '')
                cents = s.get('price') or 0
                bump(w, 'gumSales')
                if cents:
                    bump(w, 'gumUsd', cents / 100)
                n += 1
            key = j.get('next_page_key')
            if not key:
                break
            q['page_key'] = key
        sources['gumroad'] = {'ok': True, 'note': f'{n} 筆'}
    except Exception as e:  # noqa: BLE001 — 一個來源失敗不影響其他
        sources['gumroad'] = {'ok': False, 'note': f'讀取失敗：{type(e).__name__}'}

# ---------- YouTube：每天存累計數字 ----------
hist = json.loads(HIST.read_text(encoding='utf-8')) if HIST.exists() else {'youtube': []}


def num(s):
    s = s.replace(',', '').strip().upper()
    m = re.match(r'([\d.]+)\s*([KM]?)', s)
    if not m:
        return None
    return round(float(m[1]) * {'': 1, 'K': 1e3, 'M': 1e6}[m[2]])


def youtube():
    key = os.environ.get('YT_API_KEY', '').strip()
    if key:
        j = json.loads(get('https://www.googleapis.com/youtube/v3/channels?' + urllib.parse.urlencode(
            {'part': 'statistics', 'forHandle': YT_HANDLE, 'key': key})))
        st = j['items'][0]['statistics']
        return int(st.get('subscriberCount') or 0), int(st.get('viewCount') or 0), int(st.get('videoCount') or 0)
    h = get(f'https://www.youtube.com/{YT_HANDLE}/about', {'Cookie': 'CONSENT=YES+1; SOCS=CAI'})
    subs = views = vids = None
    m = re.search(r'"subscriberCountText":"([^"]+?) subscribers?"', h) or re.search(r'"subscriberCountText":\{[^}]*?"simpleText":"([^"]+?) subscribers?"', h)
    if m:
        subs = num(m[1])
    elif re.search(r'"subscriberCountText":"No subscribers"', h):
        subs = 0
    m = re.search(r'"viewCountText":"([\d,]+) views?"', h) or re.search(r'"viewCountText":\{[^}]*?"simpleText":"([\d,]+) views?"', h)
    if m:
        views = num(m[1])
    elif re.search(r'"viewCountText":"No views"', h):
        views = 0
    m = re.search(r'"videoCountText":"([\d,]+) videos?"', h)
    if m:
        vids = num(m[1])
    if subs is None and views is None:
        raise RuntimeError('頁面格式讀不到數字')
    return subs, views, vids


try:
    subs, views, vids = youtube()
    yt = [x for x in hist.get('youtube', []) if x['date'] != today.isoformat()]
    yt.append({'date': today.isoformat(), 'subs': subs, 'views': views, 'videos': vids})
    hist['youtube'] = sorted(yt, key=lambda x: x['date'])[-400:]
    sources['youtube'] = {'ok': True, 'note': f'訂閱 {subs}、累計觀看 {views}'}
except Exception as e:  # noqa: BLE001
    sources['youtube'] = {'ok': False, 'note': f'讀取失敗：{type(e).__name__}'}
    print('YouTube 錯誤：', e)

last_by_week = {}
for x in hist.get('youtube', []):
    last_by_week[week_of(x['date'])] = x               # 依日期排序，留下每週最後一筆
prev = None
for w in sorted(last_by_week):
    x = last_by_week[w]
    if x.get('subs') is not None:
        row(w)['ytSubs'] = x['subs']
    if prev and x.get('views') is not None and prev.get('views') is not None:
        row(w)['ytViews'] = max(0, x['views'] - prev['views'])
    prev = x

# 從 START 到這週每週都列出來（開發信沒寄的週記 0）
w = START
while w <= monday(today):
    r = row(w.isoformat())
    r.setdefault('sent', 0)
    r.setdefault('replied', 0)
    if sources['gumroad']['ok']:
        r.setdefault('gumSales', 0)
    w += dt.timedelta(days=7)

data = {
    'generated': now.strftime('%Y-%m-%d %H:%M'),
    'auto': ['sent', 'replied', 'gumSales', 'gumUsd', 'ytSubs', 'ytViews'],
    'sources': sources,
    'weeks': [weeks[k] for k in sorted(weeks)],
}
blob = json.dumps(data, ensure_ascii=False)
assert not re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', blob), 'stats.json 不能有 Email'
OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
HIST.write_text(json.dumps(hist, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'✓ {OUT.relative_to(ROOT)}：{len(data["weeks"])} 週；' + '；'.join(f'{k} {"✓" if v["ok"] else "✗"} {v["note"]}' for k, v in sources.items()))

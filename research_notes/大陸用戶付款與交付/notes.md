# 大陸用戶付款與交付 研究筆記（Polyglot Pages）

研究日期：2026-12-01｜研究方式：WebSearch（本工作階段網路限制，gumroad.com、guide.afdian.com 等網站無法直接開啟，所以多數結論來自搜尋摘要；官方頁面請使用者自己打開確認）
標示說明：**【有出處】**＝有網址可查；**【推估】**＝查不到可靠資料，是依一般情況推論；**【待確認】**＝資料互相矛盾或太舊。

> 先講結論：Gumroad 本身**沒有**支付寶／微信支付；大陸買家要有「能刷境外的 Visa／Mastercard」或 PayPal 才付得了，而且 Gumroad、Google Drive、GitHub Pages 在大陸都不穩或打不開。最省事的做法是「Gumroad 照舊＋檔案直接上傳 Gumroad＋示範改用影片／截圖放小紅書」，接受一部分大陸買家付不了；想真正收支付寶，要換到有支付寶的國外平台（Lemon Squeezy／Paddle），但都有審核關卡。

---

## 1. Gumroad 在大陸能不能用

| 項目 | 結論 | 出處 |
|---|---|---|
| 付款方式 | 信用卡（多數 Visa/Master/AmEx、多數金融卡）、PayPal、Apple Pay、Google Pay（美國另有 Venmo）。**沒有支付寶／微信支付**（官方說明中查不到，視為不支援）【有出處＋推估】 | https://gumroad.com/help/article/191-a-guide-to-buying-on-gumroad ・ https://gumroad.com/help/article/282-how-do-purchases-work-for-my-customers ・ https://gumroad.com/blog/p/exciting-news-we-now-accept-apple-pay |
| Google Pay 顯示 | 只有綁信用卡／金融卡時才會出現，有些國家不會出現 【有出處】 | https://gumroad.com/help/article/189-safe-gumroad-buying |
| 大陸能不能打開 | 第三方（賣中國上架服務的公司，有利益）說 Gumroad 依賴西方雲端與 PayPal/Stripe，大陸可能很慢或打不開 【有出處，但非官方實測】 | https://appinchina.co/does-gumroad-work-in-china/ |
| 雙幣卡／銀聯卡 | 查不到 Gumroad 官方說明。Gumroad 用 Stripe 處理卡片；一般經驗是**大陸發行的 Visa/Master 雙幣卡常被拒**（發卡地區、帳單地址、銀行風控），**純銀聯卡在 Gumroad 結帳頁應不能用**（沒列銀聯）【推估】 | 間接：https://gitcode.csdn.net/6aa0e4151a35784c8420aced.html （其他服務的大陸卡被拒經驗）・ https://v2ex.com/t/1171360 |
| 大陸 PayPal | 大陸用戶可以註冊 PayPal、綁部分銀行的雙幣／銀聯卡，但銀行名單說法不一 【待確認，論壇資料】 | https://www.amz123.com/ask/176TQd6E |
| 有沒有封鎖大陸買家 | 查不到 Gumroad 明文禁止大陸買家 【推估：沒有明文限制，但實際上被付款方式和網路卡住】 | — |
| 手續費 | 直接連結銷售 10%＋US$0.50，另加金流約 2.9%＋US$0.30（來源互相矛盾，Gumroad 有些頁面說已包含）；2025-01 起 Gumroad 是「代收銷售稅的商家（merchant of record）」 【有出處，第三方】 | https://checkoutpage.com/blog/gumroad-fees ・ https://www.wearefounders.uk/gumroad-fees-2026-what-sellers-actually-pay-per-sale/ |

→ 換算：$39 單款，Gumroad 抽約 $4.40＋金流約 $1.43 ≈ 實拿 $33 左右（若金流另計）【推估】。

---

## 2. 交付：檔案放哪裡大陸才下載得到

| 方式 | 大陸能不能開 | 要什麼／台灣人能不能用 | 出處 |
|---|---|---|---|
| **Google Drive**（現在的做法） | **基本上打不開**。Google 服務自 2014 年起整體被封；GreatFire 2026-07 測試 googledrive 連結 100% 受干擾 | — | https://en.greatfire.org/https/googledrive.com/host/0B6vVVAygjAjeeVZqWERGT1FITVk ・ https://www.theregister.co.uk/2014/06/03/china_blocks_google_ahead_of_tiananmen_anniversary/ |
| **GitHub Pages（github.io）** | **時好時壞、很慢**。GreatFire：github.com 2026-08 測試 50% 受干擾；某 github.io 頁 2025-12「部分受干擾」 | — | https://en.greatfire.org/https/github.com/greatfire/wiki ・ https://en.greatfire.org/8xh.github.io/3 ・ https://dev.to/21yunbox/how-to-improve-github-pages-s-access-speed-in-china-587a |
| **raw.githubusercontent.com** | 常被 DNS 污染（解析到 0.0.0.0／127.0.0.1），一般用戶多半打不開 | — | https://blog.csdn.net/fangeqin/article/details/130445815 ・ https://developer.aliyun.com/article/837428 |
| **Gumroad 直接附檔**（把 zip 上傳到 Gumroad） | 查不到實測。檔案從 Gumroad 自己的網域下載；大陸能否下載要看 Gumroad 網域本身通不通 【推估：比 Google Drive 好，因為 Google 是明確被封，Gumroad 只是慢／不穩】 | 不用額外帳號，免費 | https://gumroad.com/robots.txt（證明 public-files.gumroad.com 存在）・ https://gumroad.com/help/article/193-my-purchase-isnt-downloading |
| **Cloudflare Pages／R2** | 沒被封，但**慢**：開發者回報大陸 LCP 20 秒（調快取後約 3 秒）、另一例約 5 秒；Cloudflare 官方也說境外機房到大陸延遲高 | 台灣人可免費註冊，不用實名／備案。Cloudflare 中國網路（真正加速）要企業方案＋ICP 備案 | https://dev.to/utlkit/cloudflare-cache-hit-rate-7-90-4nm2 ・ https://juejin.cn/post/7666304686467645446 ・ https://www.cloudflare.com/en-au/network/china/ |
| **阿里雲 OSS** | 大陸區速度最好 | **大陸區要 ICP 備案**（綁自訂網域必須備案；2025-03-20 起新用戶大陸區不能用預設網域下載）→ 台灣個人幾乎做不到。香港區一般不需備案，但速度介於中間 【香港區規定待確認】 | https://help.aliyun.com/zh/oss/user-guide/dedicated-cname-domain-best-practices ・ https://www.alibabacloud.com/help/zh/oss/user-guide/access-buckets-via-custom-domain-names |
| **百度網盤** | 大陸最普及 | 要百度帳號＋手機；海外手機號註冊只限部分產品線，規定舊、不清楚 【待確認】。大陸用戶下載免費版很慢 | https://www.extrabux.com/chs/guide/6500471 |
| **藍奏雲** | 大陸可用、免費不限速 | 查不到港澳台註冊規定 【推估：大陸網站多要求大陸手機號實名】 | — |

**重點**：現在的交付（Google Drive 連結）對大陸買家**等於壞掉**——付了錢卻下載不到，會變退款或負評。這是現在就該處理的問題（不管小紅書做不做）。

---

## 3. 台灣人可用的「收人民幣／支付寶／微信」方法

| 平台 | 支付寶/微信 | 身分要求、台灣人能不能開 | 手續費 | 提領到台灣 | 風險 | 出處 |
|---|---|---|---|---|---|---|
| **Lemon Squeezy** | **有**支付寶、微信支付（一次性商品；訂閱不行） | 賣家要審核；2026 更新說 Managed Payments 只服務 35+ 國，台灣是否在內查不到 【待確認】。**注意：ShopVoice 10/22 送 Lemon Squeezy 審核未過**，同一人再申請可能也不過 | 約 5%＋$0.50（舊資料）；非美國銀行提領多 1% 【待確認】 | 銀行轉帳／PayPal | 審核不過、帳號被關 | https://docs.lemonsqueezy.com/help/checkout/payment-methods ・ https://www.lemonsqueezy.com/blog/2026-update |
| **Paddle** | **有**，但只對「地址在中國」的買家、要用人民幣（或美元）定價；支付寶要另外申請核准 | 台灣在支援國家內；只收數位商品。Paddle 對個人小賣家審核嚴（通常要網站、條款、退款政策）【推估】 | 約 5%＋$0.50 【推估，官方頁沒查到】 | 銀行電匯／PayPal | 審核、低單量可能不收 | https://developer.paddle.com/concepts/payment-methods/alipay ・ https://developer.paddle.com/concepts/payment-methods/wechat-pay ・ https://developer.paddle.com/concepts/sell/supported-countries-locales |
| **Payhip** | 官方寫「數百種本地付款方式」，但支付寶/微信要看賣家接的 Stripe 是否開通；台灣賣家多半只能接 PayPal 【推估】 | 免費開 | 免費方案 5%＋金流費 | PayPal | 實際上對大陸買家幫助有限 | https://payhip.com/faq ・ https://payhip.com/features/payments |
| **Stripe（直接）** | Stripe 支援支付寶／微信，不用大陸公司 | **台灣不在 Stripe 一般開戶國家** 【有出處但非官方清單】。合法路線只有真的設立公司（美國 Stripe Atlas 約 US$500、或香港／新加坡公司），每年有記帳、報稅成本。**不建議用別人的身分或假地址開戶** | 約 3.4%（國際卡）【推估】 | — | 開公司成本、帳號被凍結 | https://stripe.com/payments/chinese-payment-methods ・ https://stripe.com/en-cz/global |
| **PayPal（買家付款）** | 不是支付寶，但部分大陸用戶有 PayPal | 台灣個人帳戶可收款 | 收款約 4.4%＋固定費；提領台幣常見 2.5% 換匯成本（資料不一致）【待確認】 | 綁台灣銀行提領 | 大陸用戶 PayPal 普及度不高 | https://www.money101.com.tw/blog/paypal-paypal%E4%BF%A1%E7%94%A8%E5%8D%A1-%E6%94%B6%E6%AC%BE-%E6%8F%90%E9%A0%98%E6%95%99%E5%AD%B8 ・ https://mrmad.com.tw/paypal-withdrawal-tutorial |
| **Wise** | 人民幣只能**匯進大陸**（銀聯／支付寶／微信收款人）；不能把人民幣匯給台灣帳戶；微信收款只限大陸身分證或港澳通行證 | 台灣人可開 Wise，但**不能用來收大陸買家的人民幣** | — | — | 不適用 | https://wise.com/help/articles/2955298 ・ https://wise.com/zh-hk/help/articles/1bd1dHKW4uB8p0lnFbzgoZ/ |
| **面包多** | 有（站內本來就是支付寶／微信） | 查不到港澳台創作者規定；平台宣稱平均服務費 3% 【港澳台能否開：待確認】。推估提現要綁大陸支付寶／銀行卡 | 約 3% | 推估要大陸帳戶 | 提現卡關 | https://apps.apple.com/cn/app/1574811252 |
| **爱发电** | 有（官方：所有支付經支付寶、微信） | 查不到港澳台規定；推估要大陸實名＋大陸收款帳戶 【推估】 | 約 6%（舊印象）【推估】 | 推估要大陸帳戶 | 同上 | https://guide.afdian.com/faq/faq-for-creators |
| **小報童／知識星球** | 有 | 查不到港澳台規定；推估要大陸實名＋微信支付提現 【推估】 | — | 推估要大陸帳戶 | 比較適合付費專欄，不適合賣檔案 | https://quasa.io/zh/media/zhishi-xingqiu-haishi-xiaobaotong-xian-xuan-shequn-haishi-fufei-zhuanlan |
| **小紅書店鋪（個人店）** | 有（站內交易） | 開店前要升級專業號；個人店資料寫「經營者身分證」，**查不到台胞證能不能開** 【待確認】；保證金約 ¥1,000、月銷 >¥1 萬抽 5%（非官方來源） | 見左 | 推估要大陸銀行卡 | 站內交易最合規，但開不開得成不確定 | https://airwallex.com/hk/blog/xiaohongshu-store ・ https://aspireapp.com/en-hk/blog/xiaohongshu-shop-tutorial |
| **支付寶個人帳戶（自己收）** | — | 台灣人可用**台胞證**實名，但轉帳／收款功能限「境內銀行帳戶」；綁台灣信用卡不能轉帳 | — | 實際上提不回台灣 | 私下代收代付可能觸犯「未經許可辦理匯兌」、帳戶凍結 | https://tw.trip.com/blog/alipay-taiwan ・ https://www.worldfirst.com/tw/blog/business-with-china/1688-daifu-taiwan-payment-guide/ |

**小結**：中國平台（面包多、爱发电、小報童、知識星球、小紅書店）錢收得到，但**提現大多要大陸實名＋大陸銀行／支付寶帳戶**（推估）；台灣人辦台胞證＋大陸銀行卡要親自去大陸，對個人副業太重。國外平台中，**真正有支付寶的只有 Lemon Squeezy 和 Paddle**，都要審核。

---

## 4. 示範站在大陸打不開時

- **小紅書站內放示範影片／截圖輪播**（最穩）：每款模板錄 15–30 秒手機＋電腦滑動畫面，直接當筆記內容；大陸用戶完全不用連外 【推估，無需出處】。
- **Cloudflare Pages**：比 GitHub Pages 穩（沒被封），但大陸仍可能 3–20 秒才載完；設定快取規則可明顯改善（20 秒→3 秒的案例）【有出處】 https://juejin.cn/post/7666304686467645446 ・ https://dev.to/utlkit/cloudflare-cache-hit-rate-7-90-4nm2
- 有人在 Cloudflare Pages 前面加騰訊 EdgeOne 加速（延遲 300ms→30–40ms），但 EdgeOne 大陸節點要備案 【有出處＋推估】 https://website-hexo-blog.pages.dev/en/archives/24-CF-page-to-EdgeOne
- Gitee Pages 等大陸服務要實名、審查，台灣人不適用 【有出處】 https://dev.to/21yunbox/how-to-improve-github-pages-s-access-speed-in-china-587a

---

## 5. 法規與平台規則風險

### 小紅書導流
- 《交易導流違規管理細則》**2025-03-12 生效**：除了小紅書商城、直播購物車、官方留資元件以外，**任何引導站外交易都算違規**，包括筆記、評論、個人頁、私訊放連結／QR code／聯絡方式、多帳號配合導流。處罰：警告、限流、限制直播，到永久封號 【有出處】
  - https://m.gmw.cn/2025-03/12/content_1303989067.htm ・ https://www.jiemian.com/article/12228571.html
- 社區公約也明寫「不要在個人頁、評論、私信把交易引到站外」【有出處】（同上）
- → **在小紅書放 Gumroad 連結、私訊傳付款連結都屬於違規導流**，帳號有被限流或封號的風險。只用小紅書做「展示＋品牌」，讓人自己搜尋品牌名找到賣場，風險較低但仍屬灰色 【推估】。

### 台灣報稅／外匯（請會計師確認）
- 若所得屬「大陸地區來源所得」，依《兩岸人民關係條例》第 24 條要**併入綜合所得稅**；大陸已繳稅可扣抵（要大陸公證＋海基會驗證）；這類所得國稅局查不到資料，漏報容易被補稅加罰 【有出處】
  - https://www.cna.com.tw/news/firstnews/201805050195.aspx ・ https://www.etax.nat.gov.tw/etwmain/tax-info/understanding/tax-q-and-a/national/individual-income-tax/exemption-scope/rule/Gwn7jQb
- 經 Gumroad（美國、代收稅的商家）賣出的錢，所得來源可能被認定為 Gumroad 支付的海外所得，而不是大陸來源 → 海外所得每戶一年未達 100 萬台幣不用計入基本所得額 【推估，需會計師確認】
- 外匯：國外平台匯入台灣，單筆結匯金額大時銀行會要求申報（新台幣 50 萬元以上要填申報書）【推估，依中央銀行外匯收支申報辦法的一般規定】
- 私下用他人支付寶代收再換台幣：可能觸犯「未經許可辦理匯兌」【有出處】 https://www.worldfirst.com/tw/blog/business-with-china/1688-daifu-taiwan-payment-guide/

---

## 建議（待使用者決定）

### 做法 A（最簡單，建議先做）：Gumroad 不換，修交付＋示範，小紅書只做展示
1. **把 zip 直接上傳到 Gumroad**（商品 Content 頁附檔），Google Drive 連結留作備用。
2. 每款模板做 1 支示範影片＋3–5 張截圖，放小紅書筆記；示範站另外搬一份到 Cloudflare Pages（GitHub Pages 保留）。
3. 小紅書**不放連結、不私訊傳連結**；個人頁只寫品牌名「Polyglot Pages」。賣場頁註明：「付款需境外 Visa／Mastercard 或 PayPal；大陸雙幣卡可能被拒」。
- 估計：額外手續費 0（維持 Gumroad 約 13–15%）；設定時間約 3–5 小時（上傳檔案 30 分鐘、錄影＋截圖 2–3 小時、Cloudflare Pages 1 小時）；風險：低。缺點是**大陸只有持境外卡／PayPal 的人買得到**，推估大陸讀者能成交的比例很低（可能只有一成上下，推估）。
- 提高上限：時間效率——影片和截圖同時可用在 IG／Gumroad 頁，一次做多處用。

### 做法 B（想真的收支付寶時）：試申請 Lemon Squeezy 或 Paddle 開一個「人民幣價」商品
- Lemon Squeezy：結帳頁有支付寶／微信，不用另外設定；但 **ShopVoice 10/22 已被拒過**，Polyglot Pages 再申請要先想好差在哪（需要使用者判斷要不要再試）。
- Paddle：支付寶要另外申請、只對大陸地址＋人民幣定價顯示。
- 估計：手續費約 5%＋$0.50（比 Gumroad 便宜，推估）；設定時間 1–2 週（審核）＋2–4 小時（上架）；風險：中——審核可能不過，就算過了，大陸買家仍要能打開國外結帳頁；小紅書導流規則一樣適用。
- 提早：若審核通過，人民幣定價（例如單款 ¥199）對大陸買家門檻較低，推估轉換率可明顯提高，但無數據。

**不建議**：用別人的大陸身分開面包多／小紅書店、借人頭支付寶收款、為了 Stripe 用假地址開海外帳戶——違反平台規則，也可能觸法。

---

### 需要使用者自己確認的事（搜尋查不到）
1. 用大陸朋友實測：能否打開 polyglotpages.gumroad.com、能否用他的雙幣卡／PayPal 付款、能否下載 Gumroad 附檔。
2. Lemon Squeezy 2026 是否接受台灣賣家（看官方支援國家清單）。
3. 小紅書個人店是否接受台胞證（問小紅書商家客服）。
4. Gumroad 收入在台灣如何申報（問會計師）。

### 研究限制
- 本工作階段無法直接開啟 gumroad.com、guide.afdian.com 等網站（網路限制），結論多來自搜尋摘要；第三方來源不少是競爭對手或服務商的行銷文章，已標示。

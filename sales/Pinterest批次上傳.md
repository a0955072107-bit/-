# Pinterest 一次排好 167 張（批次上傳 CSV）

不用每天發、不用拖 167 張圖：上傳一個 CSV，Pinterest 會依網址自己抓圖，照排好的時間每天發 15 張（11/26～12/7，台灣時間 09:00～23:00）。

## 開始前（只做一次）
1. **確認 Gumroad 模板商品都已發布**：圖片的連結會連到各模板的商品頁。還沒上架完的話，跟 Claude 說新的開始日期，重新產生 CSV：`python3 scripts/pins/bulk-csv.py 2026-11-28`
2. **先建好 5 個看板**（名稱要一字不差，設為公開）。可以叫擴充功能建：
   - Small Business Website Templates
   - Multilingual Website Templates
   - Animated Website Templates
   - Small Business Website Ideas
   - ホームページ テンプレート

## 上傳（你做，約 3 分鐘）
1. 電腦打開 Pinterest，右上角 **建立（Create）** → **建立 Pin** → 找 **批次建立 Pin（Bulk create Pins）**。
   （有些帳號在 **Pinterest 商業中心 → 建立 → 批次建立 Pin**。）
2. **上傳 .csv 檔** → 選 `pinterest-bulk.csv`。
3. Pinterest 會檢查每一列。有錯誤的列會標出來，截圖給 Claude。
4. 確認後送出。之後每天會自動發 15 張，在「已排程的 Pin」裡看得到。

## 注意
- 一個 CSV 最多 200 張，這份有 167 張。
- Pinterest 最多只能排到 30 天後。
- 圖片網址是 `https://a0955072107-bit.github.io/-/pins/…`，要等 GitHub 合併、部署完成後才抓得到圖。
- 之後每週日的新圖，Claude 會另外產生一份小 CSV。

---

## 11/23 更新：100 張預排上限
Pinterest 同時最多只能有 100 張預排 Pin。目前已排 100 張（原始第 1～98 列，11/26 09:00～12/2 16:00）。剩下 67 張分 2 次補：

| 檔案 | 張數 | 發布時間（台灣） | 什麼時候上傳 |
|---|---|---|---|
| `pinterest-remaining-1.csv` | 45 | 12/3 09:00～12/5 23:00 | **11/29 早上**（11/26～28 發出 45 張，空出名額） |
| `pinterest-remaining-2.csv` | 10 | 12/6 09:00～12/6 19:00 | **12/1 早上**（11/29～30 再空出 30 個） |

- 上傳前到「已排程」確認數量 ≤ 55（第 1 次）或 ≤ 78（第 2 次），名額才夠。
- 第 99 列的草稿要刪掉，它已經包含在 remaining-1 裡。
- 之後新增的 Pin：一次上傳的張數不要超過「100 − 目前已排程數」。

### 11/23～11/25 先發 12 張（立即發布，不佔預排名額）
只挑連到**已上架商品**的 Pin：`pinterest-now-2026-11-23.csv`、`-11-24.csv`、`-11-25.csv`，各 4 張，Publish date 留空＝上傳後立即發布。剩下的 55 張照上表分 2 次補。

### 11/23 再調整：剩下 55 張全部改成立即發布（取消 11/29、12/1 的補排）
| 上傳日 | 檔案 | 張數 | 連結 |
|---|---|---|---|
| 11/23（今天） | `pinterest-now-2026-11-23-extra.csv` | 17 | 商品 11/26 才上架，先連到商店首頁 |
| 11/24 下午（上架 10 款之後） | `pinterest-now2-2026-11-24.csv` | 19 | 各模板商品頁 |
| 11/25 下午（上架 10 款之後） | `pinterest-now2-2026-11-25.csv` | 19 | 各模板商品頁 |
`pinterest-remaining-1.csv`、`-2.csv` 不用再傳。

---

## 12/3 起新排程：`pinterest-2026-12-03.csv`（40 張，12/3～12/6 每天 10 張，台灣 09:00～23:00）
- 內容：dental＋新四款（tcm、canton、hair、tutor）各 4 張（a、b、c、e；d 留到下一批，因為同一天同一連結不重複）、Motion 5 款各 2 張（新樣式 h 英文、i 繁中，全放 Animated Website Templates）、10 款舊模板的新樣式 h 各 1 張。
- 看板：Small Business Website Templates 10、Small Business Website Ideas 10、Animated Website Templates 10、Multilingual Website Templates 5、ホームページ テンプレート 5。
- **上傳前到「已排程」看數量，要 ≤ 60**（100 − 40）才放得下；不夠就先別傳，跟 Claude 說可用名額，重切一份。
- 這份已含 `pinterest-dental-2026-12.csv`、`pinterest-new4-2026-12.csv` 的 a／b／c／e 圖；**那兩份不要再傳**，不然會重複。
- 圖片要等這份合併到 main、GitHub Pages 部署完成後才抓得到。
- **上傳前也看「已排程」裡 12/3～12/6 還有沒有 `pinterest-bulk-fix.csv` 的 Pin**（那份排到 12/7）；有的話會和這份同日重複連到同款，先跟 Claude 說，再調整。
- 重產這份 CSV：`python3 scripts/pins/schedule-csv.py`；重產 h／i 圖：`VARIANTS=h,i node scripts/pins/make.js <slug>`（截圖時間固定成週二白天，避免「今日營業」顯示 Closed；motion/restaurant 例外見 make.js 註解）。

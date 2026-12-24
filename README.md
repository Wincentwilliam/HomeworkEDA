# MrBeast 頻道影片標題與觀看成效分析

**研究問題：標題中的美元金額越大，觀看次數就越高嗎？**
*Do larger dollar amounts in video titles go with higher view counts?*

- 作者：洪偉升（資訊工程學系三年級）
- 課程：資料科學課程作業
- 資料來源：YouTube Data API v3，擷取日期 2026-12-24
- 資料範圍：1,024 支影片，2012–2026 年，總觀看次數 151,204,665,740

互動儀表板支援繁體中文（預設）、English 與 Bahasa Indonesia，包含篩選器、圖表、隨機影片播放與深色模式。直接開啟 `index.html` 即可使用，或透過 GitHub Pages 發布。

## 主要發現

以下數字皆由 `data/mrbeast_videos_clean.csv` 計算，集中趨勢一律使用中位數，空白欄位視為缺失值而非 0。

### 1. 金額與觀看次數的相關，在同年比較後幾乎消失

分析範圍為 2018–2026 年長影片且片長不超過 3600 秒，共 319 支；其中標題含美元金額者 141 支。

- 金額（`nominal_usd`）與觀看次數的 Spearman 相關係數為 **0.44**。
- 改與同年指數（`indeks_tahun_sama`，觀看次數除以同年、同格式影片的中位觀看次數）比較後，相關係數降為 **0.07**。

也就是說，金額較大的標題多半出現在頻道規模較大的後期年份；把年份因素拿掉、在同一年內比較後，金額大小與觀看表現之間幾乎沒有關係。這是相關性描述，不代表因果關係。

### 2. 「價格對比」類別的同年指數中位數最高，但樣本很小

同一分析範圍（319 支）內，各主題的同年指數中位數以**價格對比**最高，為 **1.32**，但只有 **13 支**影片，解讀時需保留。次高為生存挑戰（1.21，47 支）。

### 3. Shorts 的觀看與互動中位數高於長影片（2022–2026）

片長不超過 3600 秒的影片中：

| 格式 | 影片數 | 觀看次數中位數 | 互動率中位數 |
| --- | ---: | ---: | ---: |
| Shorts | 215 | 339,922,060 | 2.09% |
| 長影片 | 107 | 250,808,442 | 1.78% |

## 分析範圍與定義

- 預設範圍：2018–2026 年、格式為長影片、片長 `durasi_detik <= 3600`，共 319 支。超過 3600 秒的 12 支影片只計入總數與總觀看次數，不進入任何圖表與發現。
- `nominal_usd`：標題中最大的美元金額；標題無金額時為空白（缺失），共 811 支。
- `ada_uang_di_judul`：標題是否含美元金額（有／無）。
- `indeks_tahun_sama`：觀看次數 ÷ 同年、同格式影片的觀看次數中位數；1.0 代表該年典型水準。
- `engagement_rate_persen`：互動率（%）。
- `kategori`：依標題關鍵字自動分類的主題（其他、競賽對決、公益與贈送、生存挑戰、購物消費、價格對比）。

## 方法與限制

- 集中趨勢使用中位數，避免少數爆紅影片拉高平均。
- Shorts 定義為 2022 年起、片長 180 秒以內的影片。
- 主題由標題關鍵字自動判定，可能誤分；「其他」類別佔比較高。
- 標題金額不一定是獎金，也可能是價格、成本或誇飾數字。
- 較新的影片累積觀看的時間較短，跨年份直接比較觀看次數會低估新影片，因此另以同年指數比較。
- 相關不代表因果：金額、年份、頻道成長與製作規模彼此相關，本分析無法分離各自的影響。

## 專案結構

```
.
├── index.html                          # 互動儀表板（單一檔案，資料內嵌）
├── data/
│   └── mrbeast_videos_clean.csv        # 清理後資料（1,024 支影片）
└── analysis/
    └── verify_numbers.py               # 重算 README 中的主要數字
```

## 重現數字

```bash
python3 analysis/verify_numbers.py
```

腳本會印出總數、預設範圍影片數（應為 319）、兩個 Spearman 相關係數（約 0.44 與 0.07）、各主題同年指數中位數，以及 Shorts 與長影片的觀看／互動中位數。

## English summary

This dashboard asks whether larger dollar amounts in MrBeast video titles go with higher view counts, using 1,024 videos (2012–2026) from the YouTube Data API v3, collected 2026-12-24. In the default scope (2018–2026 long videos up to 3600 seconds, 319 videos), the Spearman correlation between title amount and views is 0.44, but only 0.07 against a same-year index (views divided by the median views of same-year, same-format videos), suggesting the headline association mainly reflects channel growth over time. The price-comparison topic has the highest median same-year index (1.32, only 13 videos). From 2022–2026, Shorts show higher median views (about 340M vs. 251M) and engagement (2.09% vs. 1.78%) than long videos. All figures are medians; blank cells are treated as missing; correlations are descriptive, not causal.

# #481 Chùa Cầu — Codex 獨立工作任務

- 站點：https://chuacau.org/
- GitHub：https://github.com/n20186005-hash/chuacau
- Google Maps：https://maps.app.goo.gl/H1Mb1t265YrSiKrK9
- 專用分支：`codex/481-chuacau-seo-expansion`（不要與其他站點共用分支或工作目錄）
- 狀態：工作規格已建立；**未代表 Codex 雲端任務已啟動、程式碼已完成或已部署**。

## 目標

將網站從日本橋（Chùa Cầu）的多語首頁，擴充為「以日本橋為起點的會安古城文化與遊覽指南」。先完成首頁 SEO 與 **15 個有獨立價值的主題頁**；後續根據索引、曝光與內容獨立性評估擴至 30+；最終候選內容為 46 個主題。**各語言翻譯不計入獨立主題數**。禁止為湊數而重複改寫同一套內容。

## 已知 GSC 數據（使用者於 2026-11-27 提供的分析摘要；需與原始最新版 GSC 核對）

- 統計 2026-08-30 至 2026-11-25：108 曝光、1 點擊，CTR 約 0.93%。
- 首頁路徑：越南語 `/` 63 曝光、英語 `/en/` 25、繁中 `/zh/` 20。
- 查詢：`chùa cầu` 14 曝光／平均 75.93；`chua cau` 8／7.25；`chùa cầu hội an tiếng anh` 4／9.75。
- 樣本極小，不能把語言頁排名高而零點擊推定為確定的 snippet 故障；比較 CTR 時要分查詢、國家、裝置與實際搜尋結果。
- 法律與 Cookie 頁面不計入獨立景點頁。

## 技術現況（以 repo README/package.json 為準）

Astro 7.2.9 + Cloudflare Adapter 14.2.5 + Tailwind 4.3.3 + TypeScript；pnpm 11.24.0 / Node 24.19.0；Cloudflare Worker 名稱 `chuacau`。**不要使用 Vercel。**

在實作前檢查 `src/pages`、`src/content`、`src/data`、`src/i18n.ts`、layout 與 SSR 路由。保持 Worker SSR 保護及 `wrangler.jsonc` 現有約束；不要隨便換依賴、修改 lockfile 或刪除現有圖片。

## 首批 15 個獨立主題（越南語 slug 為基準，英中翻譯同題不另計）

1. `/gio-mo-cua-chua-cau/` — 開放時間、橋面與廟內進入差異
2. `/ve-chua-cau/` — 古城門票與日本橋參觀規則
3. `/lich-su-chua-cau/` — 歷史及日本商貿文化
4. `/kien-truc-chua-cau/` — 建築材料、空間與觀察重點
5. `/trung-tu-chua-cau/` — 2022–2024 修復與現況
6. `/ban-do-va-loi-vao-chua-cau/` — 地圖、入口、售票處
7. `/tu-da-nang-den-chua-cau/` — 峴港前往 Chùa Cầu
8. `/thoi-diem-tham-chua-cau/` — 最佳到訪時段
9. `/chua-cau-mua-mua-va-ngap-lut/` — 雨季、河水與安全
10. `/nha-co-phung-hung/` — 馮興古宅
11. `/hoi-quan-quang-dong/` — 廣東會館
12. `/nha-trung-bay-van-hoa-nhat-ban/` — 日本文化展示館
13. `/an-gi-gan-chua-cau/` — 附近飲食與實際步行銜接
14. `/quan-ca-phe-gan-chua-cau/` — 咖啡茶館、營業時段、接回遊覽動線
15. `/lich-trinh-pho-co-nua-ngay/` — 從 Chùa Cầu 出發的半日遊

另在第二批評估 `/thuyet-minh-chua-cau-hoi-an-tieng-anh/`（越南語搜尋英文導覽需求），以及猴狗雕像、來遠橋、商港歷史、古宅、會館、夜市、親子、雨天、美食與攝影等，逐批增加至 30+，不要立刻將 46 個空頁上線。

## 首頁 SEO 與站點設計

- 保留既有首頁旅遊設計、Hero、圖片、地圖與已發布內容，不作不必要刪減；新二級頁使用相同色彩、字級、卡片、導航、頁腳。
- 首屏先回答「日本橋在哪裡／是否購票／如何參觀／怎麼抵達」。將冗長的 Google Maps 快照說明移至「資料來源或核實方式」獨立區，評分顯示使用者提供的 **4.3（29,566）** 並標清快照日期／來源，不能虛構即時值。
- 全站的圖片、評分、時間與管理主體說法必須有來源；Google Maps 營業資訊不得直接當作廟內官方開放時間；古城套票不可寫成日本橋單獨票價。
- `FAQPage` 只作正確語意標註，不宣稱可獲得 FAQ 富結果；維持 TouristAttraction/BreadcrumbList 與實際可見內容一致。
- 非官方第三方身份需清晰且真實，不要使用「待確認」「待審核」等不利於閱讀的佔位語，也不能因此把未核實資料寫成確定事實。
- 遵守多語實際翻譯：`vi`、`en`、`zh-Hant`，互相對應、切換語言時到相同主題頁；沒有簡體全文不要建立虛假 `zh-Hans`。避免串語。
- Header 的 Gallery/Reviews/Map/Nearby/Guide 對齊；來源與參考移到獨立區或專頁，頁腳保留「© 2026 Chùa Cầu · 版權所有」、獨立第三方聲明及隱私/條款/Cookie 連結，各語言完整本地化。
- 每頁 Hero（名稱＋獨立描述；有可靠評分／時間才顯示）→ 引言 → 參觀決策 → 特色/歷史/建築 → 實用資訊 → 交通與地圖 → 步行動線 → 拍照點 → 旅客須知 → FAQ 3–5 條。不得使用大量空泛套話；合理與首頁差異化。
- 管理單位資訊放第二屏並依可靠來源撰寫，不能假借官方身份或宣稱親自考察。
- 追加或保留 1–5 張**授權、能核對實際地點的照片**；不可造假實景或從不明權利來源抓圖。既有首頁圖不得替換或刪除。
- 每個景點獨立 Google Maps 精確地點鏈接，不要全部連到 Chùa Cầu 或「我的位置」。
- 周邊餐飲文章必須說明位置/步行方向、飲食類型、餐段、預算來源、能否預約（未查到就不寫）、遊覽接續，而非名單堆砌。步行時間須核對路線，不可猜。

## 檢查、交付與部署門檻

1. 開始前記錄 main SHA、git status、原始頁面數與既有多語 URL。每批修復獨立 commit；每站專屬目錄與 branch。
2. 檢查 `pnpm install --frozen-lockfile`、`npm run check`、`npm run build`、`npx wrangler deploy --dry-run`；不得聲稱檢查通過而沒有命令輸出。
3. 檢查越／英／中文每個新增 URL 200、canonical、hreflang 雙向、sitemap-index.xml、內鏈、FAQ 內容與 Schema、圖片授權、HTML 無 Markdown/註釋外露。
4. 對周邊頁面手動巡檢語言切換、頂部導航與頁腳；對圖片及導向 Google Maps 的鏈接做抽測。
5. 使用 Cloudflare Workers 部署，禁止 Vercel。推送、部署與生產驗收必須分別回報 commit SHA、構建／部署識別碼、實際網址、成功/失敗與回滾點；若缺少環境權限則明確標阻斷，不可稱「已上線」。
6. 依序分為 **P0 首頁/SEO → P1 首批 15 主題三語 → P2 30+ 主題拓展 → P3 索引/曝光監測**。把未驗證或重複主題留在候選池，不要發空頁。
7. 最終形成「已新增獨立主題數」「翻譯版 URL 數」「SEO 修復清單」「成功/失敗部署」「最新 GSC vs 基線」的明細報告，供阿飄追蹤。

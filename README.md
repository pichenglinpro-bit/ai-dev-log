# AI Dev Log (TIL)

Daily engineering notes, debugging insights, and workflow learnings distilled from day-to-day AI-assisted development (Claude Code & T3 Code).

All entries are sanitized and generalized to focus purely on reusable technical takeaways.

## Daily Index

<!-- INDEX_START -->
Total days logged: **17**

| Date | Summary | Tags |
| :--- | :--- | :--- |
| [2026-12-22](daily/2026/2026-12-22.md) | 定位本地測試 HTTP 伺服器 `request_queue_size` 預設 `5` 引發的偶發載圖失敗與零跳動無框架 Web UI（鎖定忙碌按鈕寬度、`scrollbar-gutter`、清除 `backdrop-filter` 捲動掉幀）、根治多來源網頁／ATS 爬蟲 5 類靜默歸零缺陷與 LibreSSL 2.8.3 缺乏 TLS 1.3 的環境陷阱、收斂多階段 AI 審查的「拒絕腦補」防線與批次合成驗證資料的防覆寫守衛／MIME 決定性排查，以及實踐簡報自動化結構稽核與不可逆批次清理閘門。 | `http-server`, `testing`, `css`, `web-performance`, `web-scraping`, `tls`, `llm-pipeline`, `data-validation`, `mutation-testing`, `automation`, `workflow` |
| [2026-12-21](daily/2026/2026-12-21.md) | 補齊靜態站點 TDD 反例與突變測試（捕捉 Jekyll 靜默 ANSI 黃色警告、HTML 註解／上標解析漏洞與 `.gitignore` 目錄斜線擋不住同名 Symlink）、實踐多 Worktree 平行子代理開發與無頭瀏覽器全倉英文化驗證（含 macOS `osxkeychain` 單倉憑證隔離與 Office ZIP 內層 XML 0-CJK 掃描），以及收斂跨 AI 工具的單一規則主檔與 30 天實測配置減法。 | `jekyll`, `git`, `worktree`, `testing`, `i18n`, `security`, `sqlite`, `macos`, `ai-workflow`, `automation` |
| [2026-12-20](daily/2026/2026-12-20.md) | 排除 Ruby 3.4 將 `bigdecimal` 移為 Bundled Gem 導致 Jekyll/Liquid 建置失敗與 Homebrew `PATH` 副作用、設計大規模 LLM 批次評分的兩階段漏斗（Two-Stage Funnel）搭配 SQLite WAL 斷點續跑與外部端點區域租戶除錯、識別預覽瀏覽器自動化大檔（`>1 GB`）下載遭暫存層清除的上限並即時止損，以及修復不換行空格（`U+00A0`）靜默退化與零信任取用外部開源設計規範。 | `ruby`, `jekyll`, `homebrew`, `llm-pipeline`, `sqlite`, `browser-automation`, `typography`, `security`, `workflow` |
| [2026-12-19](daily/2026/2026-12-19.md) | 根除多階段 AI 管線誤注入 Demo Fixture 的模式隔離缺陷與 Red→Green 回歸測試、以第一性原理審查實體 DOE／Bayesian Optimization 閉環中的空間混淆與耗材漂移陷阱並建立 3σ 重複性關卡、修補 Verbatim 驗證器先轉小寫抹除黏字邊界與毒藥資料無限重試（並以 `caffeinate -is` 防止 macOS 休眠斷線），以及建立文件自動排版的直接結構解析／三軌事實核查與 SSOT 測試解耦慣例。 | `llm-pipeline`, `testing`, `doe`, `bayesian-optimization`, `macos`, `validation`, `apple-pages`, `ssot`, `workflow` |
| [2026-12-15](daily/2026/2026-12-15.md) | 診斷 macOS `launchd` 受 TCC 保護攔截（`exit 126`）與批次 LLM 管線設定覆寫逾時／HTML 黏字破界誤殺、強化多源擷取存活檢查防維護誤關與獨立審查揪出的三類資料契約缺陷、修正 PDF 項目符號獨立成列的行數偏移並導入事實守衛／Anti-AI 語氣檢查與 Apple Pages 單層聚光範本程式化查核，並設計雙視角視覺閉環的五維防作弊複合目標函數。 | `macos`, `launchd`, `llm-pipeline`, `web-scraping`, `data-validation`, `pdf`, `apple-pages`, `computer-vision`, `robotics`, `workflow` |
| [2026-12-14](daily/2026/2026-12-14.md) | 根治多階段審核管線缺值死結並實作唯讀衍生狀態與副本 UI 閉環驗證、修復多源 API 真實首次發布日與分頁 `total: 0` 提前截斷及 `429` 跨查詢熔斷、收斂 F-Pattern 單一字型排版與全原生可編輯分層跨軟體交付（Pages／Keynote／SVG）、釐清 DoE／RSM 交互作用馬鞍點與 ANOVA 多重比較陷阱，並整理無外接感測器機械手臂視覺閉環四步觸發協議。 | `state-machine`, `api-design`, `pagination`, `data-pipeline`, `ux`, `doe`, `statistics`, `computer-vision`, `robotics`, `document-design` |
| [2026-12-13](daily/2026/2026-12-13.md) | 實作位元組級正則預篩與 SQLite WAL 跨進程指紋快取達成 `2.1x–2,852x` 黃金等價加速、透過 Hypothesis 屬性測試證偽揪出 8 項真實邊界反例、根治 OOXML `.docx` 複雜欄位碼超連結遺失、建立不弱化後端安全的 CSRF 自動刷新與受控式 AI 改寫＋去 AI 化節奏護欄，並收斂科學期刊級 2.5D 向量圖與免支撐霧面 PLA 視覺閉環治具設計原則。 | `performance`, `sqlite`, `property-based-testing`, `ooxml`, `security`, `csrf`, `llm-engineering`, `anti-ai`, `svg`, `cad` |
| [2026-12-12](daily/2026/2026-12-12.md) | 實作無頭 CLI 子行程設定隔離與對照探針驗證、CadQuery／OpenCascade 3D HLR 投影與跨行程位元組決定性修復、分塊平行抽取搭配多執行緒 WSGI 伺服器的執行緒安全防線、多階段雙模型管線 `3.22x` 無損加速、零跳動檔案預覽與多鍵帶寬排序 Popover，以及自動化歸檔安全防線與文本規則消歧義。 | `cli-isolation`, `cad`, `opencascade`, `concurrency`, `llm-optimization`, `frontend`, `cdp`, `security`, `sorting`, `multi-agent` |
| [2026-12-11](daily/2026/2026-12-11.md) | 實作不可變歷史產物約束下的「盤點反向擬合」與突變驗證閉環、無遮罩底部抽屜＋四角閃避與 CDP 幾何量測、規格驅動多代理 SVG 零重疊檢核與 `STARL+P` 工程敘事審計、macOS `launchd` TCC 權限攔截診斷與雙軌補跑自癒，以及逐條證據雙階段評分誤差分析與 SSOT 多軌同步稽核。 | `data-pipeline`, `mutation-testing`, `frontend`, `cdp`, `svg`, `launchd`, `macos`, `llm-evaluation`, `code-review`, `ai-workflow` |
| [2026-12-09](daily/2026/2026-12-09.md) | 實作單次 LLM 呼叫雙輸出引文防幻覺與 SHA-256 增量評估管線、跨前後端真中止機制、零網路套件本機 CLI 子行程 AI 執行層與三態推估防線、TLA+／`pycel`／SVG→PDF 確定性驗證、重型引擎 70% 瘦身與零 CDN 互動活地圖工作台，以及 macOS `launchd`＋AI 雙軌排程與零產出歸因。 | `llm-engineering`, `structured-output`, `formal-verification`, `security`, `data-pipeline`, `architecture`, `launchd`, `ai-skills`, `debugging` |
| [2026-12-08](daily/2026/2026-12-08.md) | 定位並根治多執行緒 HTTP 伺服器在 macOS `ulimit -n 256` 下的 SQLite WAL 檔案描述符洩漏、消除 ReportLab `Frame` 預設 `6pt` 內距造成的 PDF 版型偏移、揪出非單字尾符號搭配正則詞邊界（word boundary）的靜默失靈陷阱，並將架構門檻重構為僅管控正式碼 LOC 且完成跨工具兩級制開發標準落地。 | `sqlite`, `file-descriptors`, `macos`, `reportlab`, `pdf`, `regex`, `architecture-gate`, `ai-workflow` |
| [2026-12-07](daily/2026/2026-12-07.md) | 統整多來源異質日期解析與「無日期固定置底」全端一致排序、跨國地名縮寫與全名碰撞防呆、實網髒資料抽查搭配獨立唯讀審查揪出隱性 P0 方法缺失與邊界漏洞，以及跨 AI 工具「兩級制（輕量／標準）」開發規格與測試標準整合。 | `date-parsing`, `sorting`, `geocoding`, `property-based-testing`, `code-review`, `python`, `javascript`, `ai-workflow` |
| [2026-12-06](daily/2026/2026-12-06.md) | 補齊全球總經、財報 XBRL CapEx、公開 Job Board 週期差異與批次型新創佇列管線，並透過突變測試與多輪獨立唯讀審查修補 11 類真實工程邊界（月頻日曆對齊、Python ISO 週次日期陷阱、Pandas NaN Truthiness、來源前綴餓死、兩階段 `peek → commit` 去重與防幻覺區段出處強驗）。 | `data-pipeline`, `time-series`, `xbrl`, `python`, `testing`, `mutation-testing`, `code-review`, `guardrails` |
| [2026-12-05](daily/2026/2026-12-05.md) | 建構自動化情報與資料採集管線（統計自適應 Z-Score 紅燈、雙視窗偵測、60 日噪音校準、跨來源公平輪詢、防幻覺出處驗證與 Telegram HTML 無空白長行安全分段），並實踐「5 檔契約＋TDD＋突變測試＋獨立唯讀審查」多關卡閉環，以及文件與 3D CAD 產物的語意比對與邊緣像素回歸檢查。 | `data-pipeline`, `anomaly-detection`, `tdd`, `mutation-testing`, `telegram`, `semantic-diff`, `cad`, `cli` |
| [2026-12-04](daily/2026/2026-12-04.md) | 統整跨 AI 工具 Global Rules 單一真相來源與熱重載實測差異、多代理平行改寫論文的「程式重跑＋原文核對」稽核紀律、長任務 Context 膨脹對短窗口速率守門的影響、跨工具本機殘留安全清理 SOP，以及 Bookmarklet 搭配本機 Markdown 知識庫與 CSP 備援橋接架構。 | `ai-workflow`, `multi-agent`, `rules`, `verification`, `cleanup`, `bookmarklet`, `csp`, `automation` |
| [2026-12-03](daily/2026/2026-12-03.md) | 深入實作資料驅動 Discovery Loop（約束式主動學習與高雜訊穩健性驗證），並建構 ALD 薄膜跨尺度質傳數值模型（修正 Maxwell 方程、2D ADI PDE 與多機制整合），落實「原文依據 vs. 外部重構」證據分層與平行回滾隔離。 | `active-learning`, `bayesian-optimization`, `discovery-loop`, `ald`, `mass-transfer`, `numerical-simulation`, `workflow` |
| [2026-12-02](daily/2026/2026-12-02.md) | 建置去敏 AI 日誌管線與 Git 多帳號隔離；實踐雙模型審查閉環、決定性向量 PDF／3D STEP 讀回驗證、浮點進位防護與突變抽查，並整合 ALD 質傳 2D 互動圖冊。 | `git`, `automation`, `security`, `testing`, `cad`, `pdf`, `multi-agent`, `ald` |
<!-- INDEX_END -->

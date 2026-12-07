# AI Dev Log (TIL)

Daily engineering notes, debugging insights, and workflow learnings distilled from day-to-day AI-assisted development (Claude Code & T3 Code).

All entries are sanitized and generalized to focus purely on reusable technical takeaways.

## Daily Index

<!-- INDEX_START -->
Total days logged: **6**

| Date | Summary | Tags |
| :--- | :--- | :--- |
| [2026-12-07](daily/2026/2026-12-07.md) | 統整多來源異質日期解析與「無日期固定置底」全端一致排序、跨國地名縮寫與全名碰撞防呆、實網髒資料抽查搭配獨立唯讀審查揪出隱性 P0 方法缺失與邊界漏洞，以及跨 AI 工具「兩級制（輕量／標準）」開發規格與測試標準整合。 | `date-parsing`, `sorting`, `geocoding`, `property-based-testing`, `code-review`, `python`, `javascript`, `ai-workflow` |
| [2026-12-06](daily/2026/2026-12-06.md) | 補齊全球總經、財報 XBRL CapEx、公開 Job Board 週期差異與批次型新創佇列管線，並透過突變測試與多輪獨立唯讀審查修補 11 類真實工程邊界（月頻日曆對齊、Python ISO 週次日期陷阱、Pandas NaN Truthiness、來源前綴餓死、兩階段 `peek → commit` 去重與防幻覺區段出處強驗）。 | `data-pipeline`, `time-series`, `xbrl`, `python`, `testing`, `mutation-testing`, `code-review`, `guardrails` |
| [2026-12-05](daily/2026/2026-12-05.md) | 建構自動化情報與資料採集管線（統計自適應 Z-Score 紅燈、雙視窗偵測、60 日噪音校準、跨來源公平輪詢、防幻覺出處驗證與 Telegram HTML 無空白長行安全分段），並實踐「5 檔契約＋TDD＋突變測試＋獨立唯讀審查」多關卡閉環，以及文件與 3D CAD 產物的語意比對與邊緣像素回歸檢查。 | `data-pipeline`, `anomaly-detection`, `tdd`, `mutation-testing`, `telegram`, `semantic-diff`, `cad`, `cli` |
| [2026-12-04](daily/2026/2026-12-04.md) | 統整跨 AI 工具 Global Rules 單一真相來源與熱重載實測差異、多代理平行改寫論文的「程式重跑＋原文核對」稽核紀律、長任務 Context 膨脹對短窗口速率守門的影響、跨工具本機殘留安全清理 SOP，以及 Bookmarklet 搭配本機 Markdown 知識庫與 CSP 備援橋接架構。 | `ai-workflow`, `multi-agent`, `rules`, `verification`, `cleanup`, `bookmarklet`, `csp`, `automation` |
| [2026-12-03](daily/2026/2026-12-03.md) | 深入實作資料驅動 Discovery Loop（約束式主動學習與高雜訊穩健性驗證），並建構 ALD 薄膜跨尺度質傳數值模型（修正 Maxwell 方程、2D ADI PDE 與多機制整合），落實「原文依據 vs. 外部重構」證據分層與平行回滾隔離。 | `active-learning`, `bayesian-optimization`, `discovery-loop`, `ald`, `mass-transfer`, `numerical-simulation`, `workflow` |
| [2026-12-02](daily/2026/2026-12-02.md) | 建置去敏 AI 日誌管線與 Git 多帳號隔離；實踐雙模型審查閉環、決定性向量 PDF／3D STEP 讀回驗證、浮點進位防護與突變抽查，並整合 ALD 質傳 2D 互動圖冊。 | `git`, `automation`, `security`, `testing`, `cad`, `pdf`, `multi-agent`, `ald` |
<!-- INDEX_END -->

# CHANGELOG：luoying / ja-normal

## v1.1

- 聲音模型和 v1 相同，沒有重新訓練，唱起來沒有差別。
- OpenUtau 的「造訪歌手網站」改為連到藝人的官方網頁。
- 聲庫包隨附的規約更新為目前的版本，英文文件改用英文名稱 Luoying。
- 個別規約的追加條款改為只列「禁止二改」；禁止 AI 訓練已經寫在共通條款第 7 條第 4 項，規定不變。
- 安裝資料夾和 v1 同名（`luoying_v1`），直接安裝就會覆蓋舊版，原有的工程檔可以繼續使用。
- 成品 `luoying_v1.1.zip`，SHA-256 記在 `v1.1/checksums.sha256`。
- 詳見 [experiments/v1.1/EXPERIMENT.md](experiments/v1.1/EXPERIMENT.md)。

## v1（2026-12-28 打包，試聽評估通過）

- 第一個版本，從頭訓練：acoustic 100k 步；variance 訓練 80k 步，聲庫包採用 50k 的 checkpoint。
- 訓練資料 1,476 句、135.2 分鐘，其中 10 句保留為測試集。
- 音高主要落在 G3～D5；E5 以上，以及 ry、ny、hy 等拗音子音的資料很少，唱起來可能不穩定。
- 成品 `luoying_v1.zip`，529 MB，SHA-256 記在 `v1/checksums.sha256`。
- 詳見 [experiments/v1/EXPERIMENT.md](experiments/v1/EXPERIMENT.md)。

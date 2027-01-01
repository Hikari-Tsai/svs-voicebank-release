# CHANGELOG：yuyue / zh-normal

## v1.1

- 聲音模型和 v1 相同，沒有重新訓練，唱起來沒有差別。
- OpenUtau 的「造訪歌手網站」改為連到藝人的官方網頁。
- 安裝資料夾和 v1 同名（`yuyue_v1`），直接安裝就會覆蓋舊版，原有的工程檔可以繼續使用。
- 成品 `yuyue_v1.1.zip`，SHA-256 記在 `v1.1/checksums.sha256`。
- 詳見 [experiments/v1.1/EXPERIMENT.md](experiments/v1.1/EXPERIMENT.md)。

## v1（2027-01-01 打包，試唱評估通過）

- 第一個版本：acoustic 100k 步、variance 80k 步，從頭訓練。
- 訓練資料 1,244 句、137.0 分鐘，其中 10 句保留為測試集。
- 音高主要落在 A3～C5；D5 以上約 91 秒，唱起來可能較不穩定。400 個常用音節中有 48 個沒有出現，例如 en、min、nin、run、sun。
- 成品 `yuyue_v1.zip`，SHA-256 記在 `v1/checksums.sha256`。
- 詳見 [experiments/v1/EXPERIMENT.md](experiments/v1/EXPERIMENT.md)。

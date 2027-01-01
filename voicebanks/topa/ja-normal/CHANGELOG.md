# CHANGELOG：topa / ja-normal

## v3（2026-12-30 打包，2027-01-01 試唱通過）

- 清理訓練資料：移除混入的中文、英文句子和歌詞不可靠的句子，重新辨識歌詞、對齊和標註音符。資料集從 864 句減為 652 句、76.8 分鐘，其中 10 句保留為測試集。
- 改用新架構從頭訓練：acoustic 100k 步、variance 80k 步。
- OpenUtau 歌手名改為 `犬音多帕`，聲音提供者顯示為多帕；可以和 v2 同時安裝。
- 建議音域 G3～F5；E5 以上合計只有約 48 秒，唱起來可能不穩定。にゅ、ひゃ、りゃ、びゅ等 10 個假名沒有出現在訓練資料中。
- 成品 `topa_v3.zip`，528 MB，SHA-256 記在 `v3/checksums.sha256`。
- 詳見 [experiments/v3/EXPERIMENT.md](experiments/v3/EXPERIMENT.md)。

## v2（2026-12-08 打包，尚未試唱評估）

- 補錄高音資料（同一首歌 3 次，採用 100 段），資料集從 764 句增加到 864 句。F5 音符從 10 個增加到 82 個，F#5 從 0 個增加到 28 個。
- 音高抽取從 parselmouth 改為 rmvpe。
- 從 v1 160k 接著 finetune 60k 步：acoustic v2 60k + variance v2b 60k。
- 測試集從 3 段擴大到 11 段，涵蓋到 F5。
- 成品 `topa_v2.zip`，534 MB，MD5 `7e1f5de43412341551077b2ffdd6e84c`。已歸檔到 `v2/release/`（2026-12-08 複製，MD5 和原檔一致），SHA-256 記在 `v2/checksums.sha256`。
- 詳見 [experiments/v2/EXPERIMENT.md](experiments/v2/EXPERIMENT.md)。

## v1

- 從頭訓練 160k 步（acoustic `topa_acoustic_ja_v1`、variance `topa_variance_ja`）。
- **不釋出**。內部版本，只作為 v2 finetune 的起點；本倉庫不保存 v1 的聲庫包。

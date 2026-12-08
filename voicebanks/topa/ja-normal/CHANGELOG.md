# CHANGELOG：topa / ja-normal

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

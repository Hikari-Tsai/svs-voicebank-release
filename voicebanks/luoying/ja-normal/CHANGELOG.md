# CHANGELOG：luoying / ja-normal

## v1（2026-12-28 打包，尚未完成試唱評估）

- 第一個版本，從頭訓練：acoustic 100k 步；variance 訓練 80k 步，聲庫包採用 50k 的 checkpoint。
- 訓練資料 1,476 句、135.2 分鐘，其中 10 句保留為測試集。
- 音高主要落在 G3～D5；E5 以上，以及 ry、ny、hy 等拗音子音的資料很少，唱起來可能不穩定。
- 成品 `luoying_v1.zip`，529 MB，SHA-256 記在 `v1/checksums.sha256`。
- 詳見 [experiments/v1/EXPERIMENT.md](experiments/v1/EXPERIMENT.md)。

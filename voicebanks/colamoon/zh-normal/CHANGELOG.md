# CHANGELOG：colamoon / zh-normal

## v2（2026-12-29 打包，試唱評估通過）

- 加入 12 月 28 日的錄音，資料集從 1,197 句、106.9 分鐘增加到 1,701 句、154.9 分鐘，其中 10 句保留為測試集。
- 從頭訓練：acoustic 100k 步、variance 80k 步，設定和 v1 相同。
- 音高主要落在 G3～C5；D5 以上只有約 20 秒，唱起來可能不穩定。400 個常用音節中有 39 個沒有出現，例如 long、niu、run、sun。
- 成品 `colamoon_v2.zip`，531 MB，SHA-256 記在 `v2/checksums.sha256`。
- 詳見 [experiments/v2/EXPERIMENT.md](experiments/v2/EXPERIMENT.md)。

## v1

- 從頭訓練：acoustic 100k 步、variance 80k 步。
- 內部版本，沒有打包成聲庫包，只用來和 v2 比較。

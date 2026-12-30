# 實驗紀錄：犬音多帕（topa）日文聲庫 v3

| 項目 | 內容 |
|---|---|
| 日期 | 2026-12-30 |
| 程式版本 | DiffSinger `17d8140`、MakeDiffSinger `1edcd66`、GAME `69ba01d`、HubertFA `0d77172`（v0.0.6） |
| 起點模型 | 無，從頭訓練（v2 是舊架構，不能接著訓練） |
| 成品 | `topa_v3.zip`（acoustic 100k + variance 80k，528 MB） |
| 狀態 | 訓練完成，尚未在 OpenUtau 試唱評估 |

## 1. 資料

v2 的 864 句裡混有中文聊天、中文歌和歌詞標錯的句子，卻都標成日文。v3 先清理資料再重新訓練：

1. 移出 111 句中文／英文、辨識幻聽和空白的句子，並把超過 20 秒的長句切開。
2. 全部重新辨識歌詞，重新轉換讀音，並用 HubertFA 重新對齊。
3. 移出歌詞或對齊結果不可靠的句子，再用 GAME 重新標註音符。

清理由程式判斷，沒有人工試聽。結果：

- 652 句，共 76.8 分鐘，其中 10 句是測試集，不參與訓練。
- 中間 90% 的音高落在 A#3 到 C#5，中位數 F4；G3 到 F5 涵蓋 99.7%。E5 以上合計約 48 秒，G5 以上只有約 1.5 秒。
- 沒有出現的假名：にゅ、ひゃ、ひゅ、ひょ、みゃ、りゃ、ぎゅ、びゃ、びゅ、ぴゅ。
- 出現不到 5 次的音素：by 4 次，gy、py、ry 各 3 次，my、v 各 2 次。

### 音域分佈

![音域分佈](pitch_range.svg)

依 GAME 推出的音符統計。資料：[pitch_distribution.csv](data/pitch_distribution.csv)

### 音素分佈

![音素分佈](phoneme_counts.svg)

不含換氣 AP 與靜音 SP。資料：[phoneme_distribution.csv](data/phoneme_distribution.csv)

### 五十音覆蓋

![五十音覆蓋](kana_coverage.svg)

「を」計入「お」、「ぢ」「づ」計入「じ」「ず」；促音「っ」刻意不標。資料：[kana_stats.csv](data/kana_stats.csv)

### 資料檔

| 檔案 | 內容 |
|---|---|
| [`data/segments.csv`](data/segments.csv) | 每句一列：長度、音域、是否為測試集 |
| [`data/pitch_distribution.csv`](data/pitch_distribution.csv) | 每個半音的音符數和演唱秒數（GAME 推出的音符） |
| [`data/phoneme_distribution.csv`](data/phoneme_distribution.csv) | 每個音素的次數、總時長和長度中位數 |
| [`data/kana_stats.csv`](data/kana_stats.csv) | 每個假名的次數 |

CSV 和圖片都由 [`scripts/dataset_charts.py`](../../../../../scripts/dataset_charts.py) 依 v3 訓練用的 `transcriptions.csv` 產生。

## 2. 訓練設定

| 項目 | acoustic | variance |
|---|---|---|
| 訓練步數 | 100k | 80k |
| 聲庫包採用的步數 | 100k | 80k |
| 主幹 | lynxnet2，1024 ch × 6 層；reflow + shallow diffusion | pitch 用 lynxnet2，512 ch × 6 層；預測音長和音高 |
| `hidden_size` | 384 | 384 |
| 批次 | 25000 frames / 32 | 40000 frames / 24 |
| 資料增強 | 音高平移 -5～+5、時間伸縮 0.5～2 | — |

- 優化器：Muon + AdamW，lr 0.0006；StepLR，每 5k 步乘 0.8。精度 16-mixed。
- 音高抽取：rmvpe。聲碼器：`pc_nsf_hifigan 2025.02`。
- 合併的音素（7 組）：SP/cl、d/dy、g/gw、h/hy、k/kw、s/sw、t/ty。

## 3. 結果

聲庫包採用的 checkpoint 的 val_loss：acoustic（100k）0.262、variance（80k）0.266。擴散模型的 loss 會大幅跳動，不能用來判斷音質，要靠試聽決定。

和 v2 的合成比較（數值都是越低越好）：

| 項目 | v2 | v3 |
|---|---|---|
| **兩版都沒練過的 4 句新歌** | | |
| 音高偏離樂譜 | 6.5 音分 | 3.8 音分 |
| 咬字錯誤率（Whisper 辨識） | 7.0% | 5.2% |
| **兩版都練過的 12 句** | | |
| 梅爾頻譜誤差，沿用原唱的時間和音高 | 0.403 | 0.301 |
| 咬字錯誤率，時間和音高由模型產生 | 9.6% | 9.6% |
| **v3 的 10 句測試集（v2 練過，對 v2 有利）** | | |
| 梅爾頻譜誤差，沿用原唱的時間和音高 | 0.382 | 0.577 |
| 音素邊界的時間誤差，時間由模型產生 | 9.3 ms | 14.2 ms |
| 咬字錯誤率，時間和音高由模型產生 | 6.1% | 5.5% |

只有第一組對兩版公平，但只有 4 句，不能據此認定 v3 比較好，仍要靠試聽決定。

## 4. 待辦

- [ ] 在 OpenUtau 試唱評估。
- [ ] 和 v2 盲聽比較。
- [ ] 補錄 E5 以上的高音，以及含にゅ、ひゃ、りゃ、びゅ等拗音的歌詞。

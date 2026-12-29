# 實驗紀錄：月洛櫻（luoying）日文聲庫 v1

| 項目 | 內容 |
|---|---|
| 日期 | 2026-12-28 |
| 程式版本 | DiffSinger `17d8140`、MakeDiffSinger `1edcd66`、GAME `69ba01d`、HubertFA `0d77172`（v0.0.6） |
| 起點模型 | 無，從頭訓練 |
| 成品 | `luoying_v1.zip`（acoustic 100k + variance 50k，529 MB） |
| 狀態 | 訓練、匯出和打包都完成了，**尚未完成試唱評估** |

## 1. 資料

原始錄音是 3 小時的日文乾聲。切句、標註、對齊和品質檢查的過程，見訓練前的[資料集報告](report/README.md)。該報告統計的是 1,531 句；移出 55 句疑似歌詞標錯的句子後，實際用於訓練的是下列資料：

- 1,476 句，共 135.2 分鐘，其中 10 句（每個錄音分段各一句）是測試集，不參與訓練。
- 中間 90% 的音高落在 A3 到 C#5，中位數 F#4。
- 沒有出現的假名：にょ、ひゃ、ひゅ、みょ、りゃ、りゅ、ぎゃ、びゅ、ぴゃ、ぴゅ、ぴょ。

### 音域分佈

![音域分佈](pitch_range.svg)

只計入母音中段穩定的音高，秒數少於實際演唱時間，適合比較分佈。資料：[pitch_hist.csv](data/pitch_hist.csv)

### 音素分佈

![音素分佈](phoneme_counts.svg)

不含換氣 AP 與靜音 SP。資料：[phoneme_stats.csv](data/phoneme_stats.csv)

### 五十音覆蓋

![五十音覆蓋](kana_coverage.svg)

「を」計入「お」、「ぢ」「づ」計入「じ」「ず」；促音「っ」刻意不標。資料：[kana_stats.csv](data/kana_stats.csv)

### 資料檔

| 檔案 | 內容 |
|---|---|
| [`data/segments.csv`](data/segments.csv) | 每句一列：長度、音域、是否為測試集 |
| [`data/pitch_distribution.csv`](data/pitch_distribution.csv) | 每個半音的音符數和演唱秒數（GAME 推出的音符） |
| [`data/pitch_hist.csv`](data/pitch_hist.csv) | 每個半音的有效演唱秒數（RMVPE 音高） |
| [`data/phoneme_distribution.csv`](data/phoneme_distribution.csv)、[`data/phoneme_stats.csv`](data/phoneme_stats.csv) | 每個音素的次數、總時長和長度中位數 |
| [`data/kana_stats.csv`](data/kana_stats.csv) | 每個假名的次數 |

圖片由 [`scripts/dataset_charts.py`](../../../../../scripts/dataset_charts.py) 依上述 CSV 產生。

## 2. 訓練設定

| 項目 | acoustic | variance |
|---|---|---|
| 訓練步數 | 100k | 80k |
| 聲庫包採用 | 100k | **50k** |
| 主幹 | lynxnet2，1024 ch × 6 層；reflow + shallow diffusion | pitch 用 lynxnet2，512 ch × 6 層；預測音長和音高 |
| `hidden_size` | 384 | 384 |
| 批次 | 25000 frames / 32 | 40000 frames / 24 |
| 資料增強 | 音高平移 -5～+5、時間伸縮 0.5～2 | — |

- 優化器：Muon + AdamW，lr 0.0006；StepLR，每 5k 步乘 0.8。精度 16-mixed。
- 音高抽取：rmvpe。聲碼器：`pc_nsf_hifigan 2025.02`。
- 沒有出現的音素併入相近的音：cl→SP、dy→d、gw→g、py→p、sw→s、ty→t、v→b。

## 3. 結果

聲庫包採用的 checkpoint 的 val_loss：acoustic（100k）0.307、variance（50k）0.259。擴散模型的 loss 會大幅跳動，不能用來判斷音質，要靠試聽決定。

## 4. 待辦

- [ ] 在 OpenUtau 試唱評估，特別是 E5 以上和拗音。
- [ ] 確認錄音第 9 段的最高音（G5、G#5）是演唱還是喊聲。
- [ ] 補錄 E5 以上的高音，以及含拗音的歌詞。

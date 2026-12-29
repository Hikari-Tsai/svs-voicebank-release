# 實驗紀錄：可樂月月（colamoon）中文聲庫 v2

| 項目 | 內容 |
|---|---|
| 日期 | 2026-12-29 |
| 程式版本 | DiffSinger `17d8140`、MakeDiffSinger `1edcd66`、GAME `69ba01d`、HubertFA `0d77172`（v0.0.6） |
| 起點模型 | 無，從頭訓練 |
| 成品 | `colamoon_v2.zip`（acoustic 100k + variance 80k，531 MB） |
| 狀態 | 訓練完成，試唱評估通過 |

## 1. 資料

- 1,701 句，共 154.9 分鐘，來自 12 月 14 日、24 日和 28 日的三次錄音。v1 只用前兩次，共 1,197 句、106.9 分鐘。
- 其中 10 句是測試集，不參與訓練；都來自前兩次錄音，所以可以和 v1 直接比較。
- 中間 90% 的有效音高落在 G#3 到 A#4，中位數 E4；G3 到 C5 涵蓋 97%。D5 以上合計約 20 秒。
- 400 個常用音節中，361 個有出現，其中 101 個不到 10 次。沒有出現的 39 個：zha、fo、ei、dei、zei、pou、cou、sou、pen、nen、cen、ang、beng、zeng、seng、lia、pie、nie、niao、miu、niu、nin、kua、zhua、chuo、zhuai、chuai、tuan、shuan、zuan、cuan、tun、run、sun、weng、long、nüe、lüe、jiong。
- 出現最少的音素：iong 10 次、vn 33 次、er 40 次。

### 音域分佈

![音域分佈](pitch_range.svg)

只計入母音中段穩定的音高，秒數少於實際演唱時間，適合比較分佈。資料：[pitch_hist.csv](data/pitch_hist.csv)

### 音素分佈

![音素分佈](phoneme_counts.svg)

不含換氣 AP 與靜音 SP。資料：[phoneme_stats.csv](data/phoneme_stats.csv)

### 音節覆蓋

![音節覆蓋](syllable_coverage.svg)

聲母 × 韻母，標注音和拼音，不分聲調。資料：[syllable_stats.csv](data/syllable_stats.csv)

### 資料檔

| 檔案 | 內容 |
|---|---|
| [`data/segments.csv`](data/segments.csv) | 每句一列：長度、音域、是否為測試集 |
| [`data/pitch_distribution.csv`](data/pitch_distribution.csv) | 每個半音的音符數和演唱秒數（GAME 推出的音符） |
| [`data/pitch_hist.csv`](data/pitch_hist.csv) | 每個半音的有效演唱秒數（RMVPE 音高） |
| [`data/phoneme_distribution.csv`](data/phoneme_distribution.csv)、[`data/phoneme_stats.csv`](data/phoneme_stats.csv) | 每個音素的次數、總時長和長度中位數 |
| [`data/syllable_stats.csv`](data/syllable_stats.csv) | 每個音節的次數 |

圖片由 [`scripts/dataset_charts.py`](../../../../../scripts/dataset_charts.py) 依上述 CSV 產生。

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
- 音素採 opencpop-extension 字典，沒有合併音素。

## 3. 結果

聲庫包採用的 checkpoint 的 val_loss：acoustic（100k）0.228、variance（80k）0.311。擴散模型的 loss 會大幅跳動，不能用來判斷音質，要靠試聽決定。

用 10 句測試集比較 v1 和 v2，每句各合成 3 次，下表是平均：

| 項目（越低越好） | v1 | v2 |
|---|---|---|
| 梅爾頻譜誤差，沿用原唱的時間和音高 | 0.615 | 0.611 |
| 梅爾頻譜誤差，時間和音高也由模型產生 | 0.743 | 0.731 |
| 音高差超過 100 音分的比例，音高由模型產生 | 7.5% | 6.8% |
| 音素邊界的時間誤差，時間由模型產生 | 15.9 ms | 15.0 ms |
| 咬字錯誤率（Whisper 辨識），時間和音高由模型產生 | 6.9% | 7.3% |

兩個版本的差距都很小，測試集也只有 10 句，不能據此認定 v2 比較好。v2 已在 OpenUtau 試唱評估通過。

## 4. 待辦

- [x] 在 OpenUtau 試唱評估。
- [ ] 和 v1 盲聽比較。
- [ ] 補錄 C#5 以上的高音，以及含 long、niu、run、sun 等音節的歌詞。

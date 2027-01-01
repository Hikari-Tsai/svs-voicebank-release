# 實驗紀錄：羽月（yuyue）中文聲庫 v1

| 項目 | 內容 |
|---|---|
| 日期 | 2027-01-01 |
| 程式版本 | DiffSinger `17d8140`、MakeDiffSinger `1edcd66`、GAME `69ba01d`、HubertFA `0d77172` |
| 起點模型 | 無，從頭訓練 |
| 成品 | `yuyue_v1.zip`（acoustic 100k + variance 80k，532 MB） |
| 狀態 | 訓練完成，試唱評估通過 |

## 1. 資料

- 1,244 句，共 137.0 分鐘，來自 15 份錄音；錄音先降噪，再切成句子。切出的 1,327 句中，83 句因為重複、歌詞不符或標記異常等原因沒有採用。
- 其中 10 句是測試集，不參與訓練。
- 中間 90% 的有效音高落在 A3 到 C5，中位數 F4；G3 到 C5 涵蓋 95%。D5 以上合計約 91 秒。
- 400 個常用音節中，352 個有出現，其中 95 個不到 10 次。沒有出現的 48 個：ga、za、fo、ei、zei、ou、pou、cou、zan、en、nen、cen、pang、nang、sang、keng、seng、lia、qia、pie、nie、miu、niu、bin、min、nin、niang、cu、chuo、zhuai、chuai、shuai、tuan、zhuan、shuan、ruan、zuan、cuan、dun、tun、zhun、run、zun、sun、nong、nüe、jiong、qiong。
- 出現最少的音素：iong 8 次、er 33 次、vn 33 次。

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
| 批次 | 25000 frames / 32 | 80000 frames / 48 |
| 資料增強 | 音高平移 -5～+5、時間伸縮 0.5～2 | — |

- 優化器：Muon + AdamW，lr 0.0006；StepLR，每 5k 步乘 0.8。精度 16-mixed。
- 音高抽取：rmvpe。聲碼器：`pc_nsf_hifigan 2025.02`。
- 音素採 opencpop-extension 字典，沒有合併音素。
- 聲庫包裡的 acoustic 檔名是 `yuyue_acoustic_v2`，這是訓練的編號，不是聲庫的版本。

## 3. 結果

訓練結束時的 val_loss：acoustic（100k）0.212、variance（80k）0.286。擴散模型的 loss 會大幅跳動，不能用來判斷音質，要靠試聽決定。

用 10 句測試集比較不同步數，每句各合成 2 次，下表是平均，越低越好：

| acoustic 步數（沿用原唱的時間和音高） | 60k | 80k | 100k |
|---|---|---|---|
| 梅爾頻譜誤差 | 0.793 | 0.776 | 0.771 |

| variance 步數（時間和音高由模型產生） | 30k | 50k | 80k |
|---|---|---|---|
| 音高差超過 100 音分的比例 | 5.2% | 5.5% | 5.2% |
| 音素邊界的時間誤差 | 11.4 ms | 11.8 ms | 11.8 ms |

acoustic 的誤差隨步數略為下降；variance 各步數的差距很小。測試集只有 10 句，這些數字只能參考。v1 已在 OpenUtau 試唱評估通過。

## 4. 待辦

- [x] 在 OpenUtau 試唱評估。
- [ ] 補錄 C#5 以上的高音，以及含 en、min、nin、run、sun 等音節的歌詞。

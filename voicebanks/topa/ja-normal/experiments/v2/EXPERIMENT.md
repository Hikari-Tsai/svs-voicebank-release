# 實驗紀錄：多帕（topa）日文聲庫 v2：補高音資料再訓練

| 項目 | 內容 |
|---|---|
| 日期 | 2026-12-07 ～ 2026-12-08 |
| 機器 | L40S-Hikari（`~/hikari`）；GPU7，後來改成 GPU6 和 GPU7 |
| 程式版本 | DiffSinger `17d8140`、MakeDiffSinger `1edcd66`、GAME `69ba01d`、HubertFA v0.0.6；環境 `venv_ds2`（torch 2.8 cu128、lightning 2.3.3、onnxsim 0.6.5） |
| 起點模型 | acoustic `topa_acoustic_ja_v1` 160k、variance `topa_variance_ja` 160k |
| 成品 | `voicebanks/topa_v2.zip`（acoustic v2 60k + variance v2b 60k，534 MB，MD5 `7e1f5de43412341551077b2ffdd6e84c`） |
| 狀態 | 訓練、匯出和打包都完成了，**還沒在 OpenUtau 試唱評估** |

---

## 1. 動機和假設

- **問題**：v1 唱高音不穩。舊資料只有 5.1% 的音框在 C#5 以上，F5 只有 10 個音符，F#5 一個都沒有。
- **假設**：補一批高音密集的錄音，從 v1 接著 finetune，不從頭訓練，就能把可用音域往上延伸到 F5～F#5，同時保留 v1 的音色和咬字。
- **判斷標準（預計）**：在 TensorBoard 和 OpenUtau 試聽 F5 附近的段落，`diff_*` 接近 `gt_*`、沒有破音或電音，就算成功。中低音也不能比 v1 差。

## 2. 資料

### 2-1 新資料（`topa/newdata`）

- 3 個檔案（`LV-REAL_01～03.wav`），是同一首歌唱 3 次，48 kHz / 24 bit。
- **切片**：用 `dsvb/slice_songs.py --target_lufs -16.3`。-16.3 是舊資料各段響度的中位數，每首歌只套一個增益（例如 LV-REAL_01 是 -2.54 dB）。切出 109 段。
- **排除**：`LV-REAL_01_014` 是講話，移到 `newdata_excluded/`。
- **Whisper 標註**：`whisper_lab.py --lang ja --ja_sokuon drop`。依你的決定，**聽錯的歌詞照原樣保留，不修正**。

| status | 段數 | 例子 |
|---|---|---|
| ok | 100 | 寫出 .lab，進入訓練 |
| review | 7 | 有數字（「100年前…」）、有英文（"It's gonna be the…"）、拉長音迴圈（「ぺーーー」「てぇぇぇ」） |
| junk | 1 | `LV-REAL_02_004`「ご視聴ありがとうございました」（幻聽） |

  review 和 junk 的段落沒有 .lab，**不進入訓練**。
- **對齊**：HFA v0.0.6，字典用 `dictionary-ja.txt`。
  - topa 的 lab 一律不寫 `cl`（っ直接省略）。
  - HFA v0.0.6 遇到 `cl` 會報 `KeyError: 'ja/cl'`，所以加了 `--ja_sokuon drop`。
- **建資料集**：`build_dataset --skip_silence_insertion`，接著 `add_ph_num`，再用 GAME-1.0-large 推音符（環境 `venv_game`）。
- 結果：`topa/newdata_raw`，100 筆。

### 2-2 合併後的資料集（`topa/topa/raw`）

| | 舊資料 | 新資料 | 合計 |
|---|---|---|---|
| 筆數 | 764 | 100 | 864 |
| 時長 | 1.58 h | 0.15 h | 1.73 h |
| C#5 以上的演唱秒數（GAME 音符） | 3.2% | 25.9% | 5.3% |
| C#5 以上的音框比例（先前用音高曲線估計） | 5.1% | 24.9% | — |

合併前的 csv 備份在 `backup_20261207/topa_transcriptions_before_newdata.csv`。

**音域變化**（音符數）：

| 音高 | 合併前 | 合併後 |
|---|---|---|
| F5 | 10 | 82 |
| F#5 | 0 | 28 |
| G5 以上 | 幾乎沒有 | 幾乎沒有 |

![高音區音符數（舊 + 新）](pitch_high_range_v2.png)

- 合併後 99% 的演唱秒數落在 A2～F5 之間（0.5%～99.5% 分位）。
- 完整音高分佈、音素和段落長度的圖表與原始資料下載見文末的 **[附錄 A](#附錄-a資料統計音高音素段落)**。
- binarize 時 DiffSinger 自動產生的分佈圖（合併前後對照）見 **[附錄 A-5](#a-5-binarize-產生的分佈圖合併前後)**。

**已知的資料問題（這次沒有處理）**：
- 稀有音素在資料裡的出現次數：`cl`、`v`、`dy`、`sw`、`gw`、`kw` 各只有 1 次；`ty`、`hy`、`by`、`my` 也少於 5 次（圖見[附錄 A-3](#a-3-音素分佈)）。
- 舊資料有 34 段超過 15 秒，最長 56 秒（圖見[附錄 A-4](#a-4-段落長度和來源)）。
- 錄音來源很集中：`20260118` 佔 46%，`01-251118_2221` 佔 35%。

## 3. 訓練設定

**和 v1 共同的設定**：
- `hidden_size: 256`：新版程式預設是 384，不寫的話 v1 的權重載入不了。
- acoustic：
  - 架構：reflow + shallow diffusion，lynxnet 主幹（1024 ch × 6 層）。
  - 資料增強：音高平移 -7～+12、時間伸縮 0.5～2。
- variance：預測音長和音高（`predict_dur` + `predict_pitch`），pitch 用 wavenet（20 層 × 256 ch）。
- 優化器：lr 0.0006；StepLR，每 10k 步乘 0.75。
- 精度：16-mixed。

**這次的改動**：

| 項目 | v1 | v2 |
|---|---|---|
| 音高抽取（pe） | parselmouth | **rmvpe** |
| binary 目錄 | acoustic 和 variance 共用 `data/topa/binary` | 分開成 `data/topa_acoustic/binary` 和 `data/topa_variance/binary` |
| 訓練方式 | 從頭訓練 160k 步 | **finetune**：從 v1 的 160k 開始，學習率重新排程，`finetune_ignored_params: []`（字典沒變，保留音素 embedding） |
| 步數 | 160k | 60k（20k 起永久保存，之後每 10k 存一次） |
| 批次 | acoustic 50000 frames / 64；variance 80000 / 48 | 不變 |

**冒煙測試**：正式訓練前，先從 160k finetune 200 步並匯出 ONNX，確認權重對得上、匯出也能成功。

## 4. 執行過程（時間是伺服器時間 +08:00）

| 時間 | 事件 |
|---|---|
| 12-07 12:01 | 用 rmvpe 重新預處理。訓練 6190.7 秒；驗證 46.1 秒（3 段） |
| 12:02 | `topa_acoustic_ja_v2` 和 `topa_variance_ja_v2` **同時**在 GPU7 上開始訓練 |
| 15:25 | variance v2 跑完 60k（3 小時 23 分，約 4.9 步/秒） |
| 16:09 | 匯出測試聲庫 `topa_v2_test_aco26k`（acoustic 26k + variance v2 60k） |
| 18:04 | acoustic 存下 50k（0→50k 共 6 小時，約 2.3 步/秒；15:25 前和 variance 共用一張卡） |
| 18:08–18:10 | **測試集從 3 段擴大到 11 段**（見第 5 節）：停掉 acoustic、重新預處理，再**從 50k 接著訓練**（沒有加 `--reset`），改用 GPU7；variance 改名 **v2b**，在 GPU6 上用新測試集從 v1 重新 finetune |
| 19:08 | acoustic 跑完 60k（50k→60k 花 58 分鐘，約 2.9 步/秒） |
| 19:54 | variance v2b 跑完 60k（1 小時 46 分，約 9.4 步/秒，獨佔一張卡） |
| 12-08 08:35 | 匯出 acoustic 60k 和 v2b 60k；用 `dsvb/package_bank.py` 打包成 `topa_v2.zip` |

## 5. 中途改動：擴大測試集

- **原因**：原本的 3 段（`01-251118_2221_153`、`_049`、`_117`）都來自同一份錄音，最高只到 D5，完全沒涵蓋這次要驗證的高音；val_loss 也跳得很厲害，看不出趨勢。
- **做法**：用 [`pick_test.py`](pick_test.py) 從每份錄音挑出 5–12 秒、以唱歌為主的段落，分低、中、高音各取樣，固定亂數種子 0。

| 錄音 | 段落 | 最高音 |
|---|---|---|
| 01-251118_2221 | 049、117、153（原有）+ 449 | E4、B4、D5、D5 |
| 20260118 | 549（低）、352（中）、231（高） | A4、B4、D#5 |
| 01-251118_2323 | 001（中）、064（高） | A4、C5 |
| 新資料 | LV-REAL_01_020、LV-REAL_03_018 | F5、F5 |

- 合計 11 段、約 100 秒。新資料只拿走 2 段，其餘 98 段繼續訓練；訓練資料變成 6136 秒。
- **代價**：
  - acoustic 50k 以前和以後的驗證數字不能直接比較。
  - variance v2 和 v2b 的驗證集不同，也不能直接比較。
  - 新測試集裡有幾段 v1 訓練過（舊資料的段落），所以 step 0（等於 v1）的驗證值會偏好，不能當作 v1 的公平基準。

## 6. 結果

### 6-1 acoustic v2（validation，單位是 loss）

| 千步 | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mel_loss（舊 3 段） | 1.705 | 0.303 | 0.146 | 0.088 | 0.182 | 0.258 | 0.182 | 0.424 | 0.228 | 0.124 | 0.108 | 0.410 | 0.323 | 0.224 |
| aux_mel_loss | 0.042 | 0.026 | 0.026 | 0.027 | 0.027 | 0.028 | 0.027 | 0.027 | 0.027 | 0.027 | 0.027 | 0.028 | 0.027 | 0.027 |

| 千步（新 11 段） | 52 | 54 | 56 | 58 | 60 |
|---|---|---|---|---|---|
| mel_loss | 0.164 | 0.175 | 0.252 | 0.232 | 0.180 |
| aux_mel_loss | 0.015 | 0.015 | 0.016 | 0.017 | 0.018 |

- mel_loss 是擴散模型隨機取樣的時間步上的 loss，本來就會大幅跳動（0.09～0.42），**看不出趨勢**。
- aux_mel_loss 比較穩定：4k 步以後一直維持在 0.026～0.028，表示 finetune 很快就收斂了。換測試集後是 0.015～0.018，緩慢上升。
- 結論：數字分不出哪個 checkpoint 比較好，要靠試聽決定。

### 6-2 variance（validation）

| 千步 | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v2 dur_loss（舊 3 段） | 0.029 | 0.061 | 0.078 | 0.090 | 0.200 | 0.074 | 0.098 | 0.078 | 0.062 | 0.080 | 0.133 | 0.092 | 0.081 | 0.092 | 0.069 | 0.078 |
| v2 pitch_loss | 0.313 | 0.007 | 0.012 | 0.006 | 0.013 | 0.007 | 0.010 | 0.005 | 0.014 | 0.023 | 0.010 | 0.007 | 0.022 | 0.033 | 0.019 | 0.005 |
| **v2b dur_loss（新 11 段）** | 0.029 | 0.151 | 0.097 | 0.068 | 0.090 | 0.069 | 0.060 | 0.054 | 0.057 | 0.067 | 0.084 | 0.062 | 0.065 | 0.056 | 0.070 | 0.065 |
| **v2b pitch_loss** | 0.431 | 0.006 | 0.008 | 0.006 | **0.004** | 0.007 | 0.007 | 0.012 | 0.007 | 0.012 | 0.012 | 0.009 | 0.016 | 0.026 | 0.019 | 0.021 |

**觀察**：
1. **v2b 的 pitch_loss 在 16k 最低（0.004），之後一路升到 0.02 左右**，可能是音高模型過擬合的跡象。最終包用的是 60k，**16k～32k 的 checkpoint 值得聽聽看**。
2. dur_loss 在 v2 和 v2b 都停在 0.06～0.09，24k 以後沒有再明顯下降。
3. step 0 兩邊的 dur_loss 都是 0.0288，但兩邊的驗證集不同，這個數字可疑：可能只是 sanity check 算的，不是完整的驗證。不要拿它當基準。

### 6-3 產出的聲庫

| 聲庫 | acoustic | variance | 用途 |
|---|---|---|---|
| `topa_v2_test_aco26k.zip`（歌手名 `Topa_ja_v2test`） | v2 26k | v2 60k | 中途試聽 |
| **`topa_v2.zip`（歌手名 `Topa_ja_v2`）** | v2 60k | **v2b 60k** | 正式版 |

兩包都內建 `pc_nsf_hifigan 2025.02` 聲碼器（`dsvocoder/`），日文音素器、圖片和 `dsdict.yaml` 沿用 v1。

## 7. 結論（目前）

- 流程完整跑通：補資料 → Whisper 標註 → HFA 對齊 → GAME 推音符 → finetune → 匯出 → 打包。
- finetune 收斂得很快：acoustic 的 aux_mel_loss 和 variance 的 pitch_loss 在 4k 步就接近最終水準，**60k 步可能太多了**。
- **核心假設（高音變好）還沒驗證**。需要試聽才能下結論，loss 數字無法回答這個問題。

## 8. 待辦和下一步

- [ ] **試聽評估**：在 OpenUtau 用同一段旋律（含 E5～F#5）比較 v1、v2test 和 v2，記錄破音、咬字和音色差異。
- [ ] TensorBoard 比較 acoustic 52k 和 60k，在 `LV-REAL_01_020` 和 `LV-REAL_03_018` 的 `diff_*` 和 `gt_*`。
- [ ] 試 variance v2b 16k～30k 的音高曲線：pitch_loss 最低的區段，可能比 60k 自然。
- [ ] TensorBoard 試聽用的聲碼器是 `nsf_hifigan 2024.02`（config 裡的 `vocoder_ckpt`），聲庫用的是 `pc_nsf 2025.02`；下次訓練要統一。
- [ ] 資料：
  - G5 以上幾乎沒有資料，要再往上補錄。
  - 稀有音素（`cl`、`v`、`dy`、`sw`、`gw`、`kw`）只靠 1 句撐住檢查，可以改用 `merged_phoneme_groups`，或補錄。
  - 舊資料裡 34 段超過 15 秒的，重新切短。
  - review 的 7 段（數字、英文、拉長音）可以手寫 .lab 收回來，大約多 30 秒的高音資料。
- [ ] 抽聽 `low_note` 在 A2～B2 的句子，確認是不是 GAME 的八度誤判（見附錄 A-2）。
- [ ] 下次 finetune 考慮縮短到 20k～30k 步，在 GPU 有空時，再做一次從頭訓練當對照。

## 附錄：檔案位置（L40S `~/hikari`）

| 項目 | 路徑 |
|---|---|
| 原始新資料 | `topa/newdata/` |
| 新資料切片 | `topa/newdata_segments/`（含 `.whisper/` 快取、`whisper_lab_report.csv`） |
| 排除的段落 | `topa/newdata_excluded/` |
| 新資料的資料集 | `topa/newdata_raw/` |
| 合併後的資料集 | `topa/topa/raw/`（864 筆） |
| 合併前的 csv | `backup_20261207/topa_transcriptions_before_newdata.csv` |
| 設定檔 | `DiffSinger/configs/config_{acoustic,variance}_topa.yaml`、`_topa_v2.yaml`、`config_variance_topa_v2b.yaml` |
| checkpoint | `DiffSinger/checkpoints/topa_acoustic_ja_v2/`、`topa_variance_ja_v2/`、`topa_variance_ja_v2b/` |
| 訓練 log | `DiffSinger/logs/topa_acoustic_ja_v2.log`、`_v2_resume.log`、`topa_variance_ja_v2.log`、`_v2b.log` |
| 換測試集的腳本 | `DiffSinger/logs/switch_acoustic_testset.sh`；挑選測試集的程式是本資料夾的 [`pick_test.py`](pick_test.py)（在 L40S 上執行），挑選結果在 `/tmp/new_test_prefixes.txt` |
| 匯出 | `DiffSinger/exports/topa_v2_{acoustic,variance}/`、`topa_v2_test_*` |
| 聲庫 | `DiffSinger/OpenUtau_Package/topa_v2/`、`topa_v2.zip`；本機 `voicebanks/` |

---

## 附錄 A：資料統計（音高、音素、段落）

**統計來源**：
- 資料：合併後的訓練 csv `topa/topa/raw/transcriptions.csv`，864 句（舊 764、新 100），已跑過 GAME。
- 音高：用 GAME 推出的音符（`note_seq` / `note_dur`）四捨五入到最近的半音，不計 `rest`。
- 音素：用 `ph_seq` / `ph_dur`，包含 SP 和 AP。
- 「新資料」指 2026-12-07 補錄的 `LV-REAL_*`。
- 統計程式：[`make_stats.py`](make_stats.py)（在 L40S 上用 venv_ds2 執行）；畫圖程式：[`make_charts.py`](make_charts.py)。

### A-1 原始資料下載

| 檔案 | 內容 | 欄位 |
|---|---|---|
| [`data/pitch_distribution.csv`](data/pitch_distribution.csv) | 每個半音的音符數和演唱秒數（G1～G#5；圖只畫 G2～A5） | `midi, note, old_notes, new_notes, total_notes, old_seconds, new_seconds, total_seconds` |
| [`data/phoneme_distribution.csv`](data/phoneme_distribution.csv) | 每個音素的出現次數和總時長（43 個，依次數排序） | `phoneme, old_count, new_count, total_count, old_seconds, new_seconds, total_seconds` |
| [`data/segments.csv`](data/segments.csv) | 每句一列（864 列）：來源錄音、新舊、是否為測試集、長度、音域 | `name, recording, subset, test, seconds, voiced_seconds, n_phonemes, n_notes, low_note, median_note, p95_note, high_note` |
| [`topa_v2_dataset_stats.zip`](topa_v2_dataset_stats.zip) | 以上三個 CSV、四張圖和兩支程式，一次下載 | — |

### A-2 音高分佈

![音高分佈](pitch_distribution_v2.png)

![高音區音符數](pitch_high_range_v2.png)

高音區的音符數（舊 + 新）：

| 音高 | C5 | C#5 | D5 | D#5 | E5 | F5 | F#5 | G5 | G#5 |
|---|---|---|---|---|---|---|---|---|---|
| 舊資料 | 403 | 240 | 220 | 130 | 66 | 10 | 0 | 2 | 0 |
| 新資料 | 144 | 101 | 101 | 81 | 47 | 72 | 28 | 4 | 1 |
| 合計 | 547 | 341 | 321 | 211 | 113 | 82 | 28 | 6 | 1 |
| 合計演唱秒數 | 126.4 | 78.6 | 78.7 | 45.4 | 22.1 | 20.5 | 6.6 | 2.0 | 0.3 |

- C#5 以上的演唱秒數：舊資料 3.2%，新資料 25.9%，合併後 5.3%。
- **F5 從 10 個音符增加到 82 個，F#5 從 0 增加到 28 個**，但 G5 以上合計只有 2.3 秒，模型在那個音域基本沒有資料可學。
- 低音端：G2 以下零星（合計約 14 秒）；但 **A2～B2 有 45 秒、358 個音符**，比上面的 C#3～F#3（約 11 秒）還多。這個斷層不像真的唱到那麼低，比較像 GAME 把部分音符判低了一個八度，最低音落在 A2～B2 的句子有 61 句，全部是舊資料（20260118 有 41 句、01-251118_2221 有 17 句、01-251118_2323 有 3 句），可以用 `segments.csv` 的 `low_note` 欄篩出來抽聽確認。如果是誤判，會影響 variance 模型學到的音高。

### A-3 音素分佈

![音素分佈](phoneme_distribution_v2.png)

**少於 5 次的音素**：

| 音素 | 次數 | 新資料是否有 | 備註 |
|---|---|---|---|
| my、by | 4、4 | by 有 2 次 | |
| hy | 2 | 無 | |
| dy、ty、gw、kw、sw、v | 各 1 | 無 | 目前靠 1 句撐住 DiffSinger 的覆蓋檢查 |
| cl | 1 | 無 | topa 的 lab 規則把っ省略，所以實際上幾乎不會出現 |

- 剛好 5 次的有 gy、py；ry 有 11 次。這些也偏少。
- 新資料完全沒有帶來新的稀有音素：它是同一首歌唱 3 次，歌詞重複。

### A-4 段落長度和來源

![段落長度分佈](segment_length_v2.png)

| 錄音 | 佔總時長 | 時數 |
|---|---|---|
| 20260118 | 46.2% | 0.80 h |
| 01-251118_2221 | 35.1% | 0.61 h |
| 01-251118_2323 | 9.9% | 0.17 h |
| LV-REAL_01 / 02 / 03（新） | 2.9% / 2.8% / 3.0% | 各 0.05 h |

- 超過 15 秒的段落有 34 段，**全部都是舊資料**。最長的三段是 `01-251118_2221_058`（56.3 秒）、`01-251118_2323_067`（48.3 秒）、`01-251118_2221_208`（37.8 秒）。
- 新資料因為切片程式的上限，全部在 15 秒以內；但有較多 2–4 秒的短句（圖中橘色的第二根柱子）。
- 測試集的 11 段在 `segments.csv` 的 `test` 欄標為 1。

### A-5 binarize 產生的分佈圖（合併前後）

DiffSinger 在 binarize 時自動輸出的兩張圖。音符數和附錄 A-2 一樣來自 GAME 的音符，可以拿來交叉核對（例如 C5：403 → 547、F5：10 → 82）。合併前的版本放在上一層的 `experiments/topa/`。

**音高（MIDI）分佈**

| 合併前（764 句） | 合併後（864 句） |
|---|---|
| ![合併前音高分佈](../midi_distribution.jpg) | ![合併後音高分佈](midi_distribution.jpg) |

**音素分佈**

| 合併前（764 句） | 合併後（864 句） |
|---|---|
| ![合併前音素分佈](../phoneme_distribution.jpg) | ![合併後音素分佈](phoneme_distribution.jpg) |

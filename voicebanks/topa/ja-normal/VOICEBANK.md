# 犬音多帕（topa / ja-normal）

## 基本資料

| 項目 | 內容 |
|---|---|
| 聲庫名稱 | <!--v:bank.name-->犬音多帕(暫)<!--/v--> |
| 藝人（聲音提供） | [多帕（topa）](../ARTIST.md) |
| 製作方 | Hikari |
| 語言 | 日文 |
| 合成框架 | DiffSinger（acoustic + variance），OpenUtau 用 |
| 聲碼器 | `pc_nsf_hifigan 2025.02`（內建於聲庫包 `dsvocoder/`，CC BY-NC-SA 4.0；合成的作品不受其限制，聲庫包不得為它收費，見[第三方元件授權](../../../THIRD_PARTY_LICENSES.md)） |
| 作品商用 | 依藝人合約與[個別規約](TERMS.md) |
| 釋出版本 | **僅 v3**（v1 為內部版本，v2 由 v3 取代，都不釋出） |
| 下載 | <!--v:bank.download-->尚未提供下載（發佈準備中）<!--/v--> |
| 安裝 | 見 [聲庫安裝教學](../../../docs/install-guide.md) |
| OpenUtau 歌手名 | <!--v:bank.singer-->Topa_ja_v3<!--/v--> |
| 可用音域 | <!--v:bank.range-->G3～F5<!--/v-->（訓練資料 99% 落在此範圍）；E5 以上資料較少，G5 以上幾乎沒有 |

## 授權

使用範圍、來源標示格式和分潤規定，見本聲庫的[個別規約（TERMS.md）](TERMS.md)；共通禁止事項見[聲庫使用規約](../../../TERMS_OF_USE.md)。

| 項目 | 內容 |
|---|---|
| 委託單位 / 合約編號 | <!--v:artist.commissioner-->多帕<!--/v--> / <!--v:artist.contract_id-->SVS-2026-TOPA-001<!--/v--> |
| 授權期間 / 地區 | <!--v:bank.license_period_region-->不限期（可依共通條款第 10 條終止） / 全世界<!--/v--> |

## 技術規格

<!--auto:specs-->
| 項目 | v3 |
|---|---|
| 編碼器（層 × 寬） | 4 × 384 |
| Acoustic 主幹（層 × 寬） | lynxnet2, 6 × 1024 |
| Pitch 主幹（層 × 寬） | lynxnet2, 6 × 512 |
| 音長預測 | 注意力式（attn） |
| 音素數 | 42 |
| 合併的音素 | 7 組 |
| 聲碼器 | pc_nsf_hifigan 2025.02 |
| 訓練移調範圍 | -5 ~ +5 半音 |
| Acoustic 參數量 | 69.1M |
| Variance 參數量 | 26.9M |
| 訓練步數（Acoustic / Variance） | 100k / 80k |
| 取樣率 / 梅爾頻帶數 | 44.1 kHz / 128 |
<!--/auto:specs-->

## 版本

| 版本 | acoustic | variance | 發佈日期 | 狀態 | 紀錄 |
|---|---|---|---|---|---|
| v1 | `topa_acoustic_ja_v1` 160k | `topa_variance_ja` 160k | — | **不釋出**（內部版本，作為 v2 finetune 的起點） | 無 |
| v2 | v2 60k | v2b 60k | — | **不釋出**（未公開，由 v3 取代） | [experiments/v2/EXPERIMENT.md](experiments/v2/EXPERIMENT.md) |
| v3 | 100k | 80k | <!--v:bank.release_date-->2026-12-30（草稿，尚未公開）<!--/v--> | <!--v:bank.status_note-->開發中（v3 尚未試唱評估）<!--/v--> | [experiments/v3/EXPERIMENT.md](experiments/v3/EXPERIMENT.md)；聲庫包 `topa_v3.zip` <!--v:bank.availability_text-->尚未提供下載<!--/v-->（不在本倉庫內，雜湊值見 [`v3/checksums.sha256`](v3/checksums.sha256)） |

各版本差異見 [CHANGELOG.md](CHANGELOG.md)。

## 實驗紀錄

v1、v2 的紀錄原樣複製自 `diffsinger-voicebank/experiments/topa`，保留原本的相對路徑，文件內的圖片和連結可以直接開啟：

| 路徑 | 內容 |
|---|---|
| `experiments/midi_distribution.jpg`、`phoneme_distribution.jpg` | 合併新資料**前**（764 句）binarize 產生的分佈圖 |
| `experiments/v2/EXPERIMENT.md` | v2 實驗紀錄：動機、資料、訓練設定、結果、待辦 |
| `experiments/v2/*.png`、`data/*.csv` | v2 資料統計圖和原始數據 |
| `experiments/v2/*.py` | 統計、畫圖、挑選測試集的程式 |
| `experiments/v3/EXPERIMENT.md` | v3 實驗紀錄：資料清理、訓練設定、和 v2 的比較、待辦 |
| `experiments/v3/*.svg`、`data/*.csv` | v3 訓練資料的統計圖和原始數據 |

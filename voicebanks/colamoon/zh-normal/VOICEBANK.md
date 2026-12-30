# 可樂月月（colamoon / zh-normal）

## 基本資料

| 項目 | 內容 |
|---|---|
| 聲庫名稱 | <!--v:bank.name-->可樂月月<!--/v--> |
| 藝人（聲音提供） | [可樂月月（colamoon）](../ARTIST.md) |
| 製作方 | Hikari |
| 語言 | 中文 |
| 合成框架 | DiffSinger（acoustic + variance），OpenUtau 用 |
| 聲碼器 | `pc_nsf_hifigan 2025.02`（內建於聲庫包 `dsvocoder/`，CC BY-NC-SA 4.0；合成的作品不受其限制，聲庫包不得為它收費，見[第三方元件授權](../../../THIRD_PARTY_LICENSES.md)） |
| 作品商用 | 依藝人合約與[個別規約](TERMS.md) |
| 下載 | <!--v:bank.download-->[colamoon_zh-normal_v2.1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/colamoon-zh-normal-v2.1/colamoon_zh-normal_v2.1.zip)（按下下載即表示同意使用規約）<!--/v--> |
| 安裝 | 見 [聲庫安裝教學](../../../docs/install-guide.md) |
| OpenUtau 歌手名 | <!--v:bank.singer-->可樂月月<!--/v--> |
| 可用音域 | <!--v:bank.range-->G3～C5<!--/v--> |

## 授權

使用範圍、來源標示格式和分潤規定，見本聲庫的[個別規約（TERMS.md）](TERMS.md)；共通禁止事項見[聲庫使用規約](../../../TERMS_OF_USE.md)。

| 項目 | 內容 |
|---|---|
| 委託單位 / 合約編號 | <!--v:artist.commissioner-->可樂月月<!--/v--> / <!--v:artist.contract_id-->SVS-2026-COLAMOON-001<!--/v--> |
| 授權期間 / 地區 | <!--v:bank.license_period_region-->不限期（可依共通條款第 10 條終止） / 全世界<!--/v--> |

## 技術規格

<!--auto:specs-->
| 項目 | v2.1 |
|---|---|
| 編碼器（層 × 寬） | 4 × 384 |
| Acoustic 主幹（層 × 寬） | lynxnet2, 6 × 1024 |
| Pitch 主幹（層 × 寬） | lynxnet2, 6 × 512 |
| 音長預測 | 注意力式（attn） |
| 音素數 | 64 |
| 合併的音素 | 無 |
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
| v2.1 | 100k | 80k | <!--v:bank.release_date-->2026-12-30<!--/v--> | <!--v:bank.status_note-->正式版<!--/v--> | [experiments/v2.1/EXPERIMENT.md](experiments/v2.1/EXPERIMENT.md)；聲庫包 `colamoon_v2.1.zip` <!--v:bank.availability_text-->可下載<!--/v-->（不在本倉庫內，雜湊值見 [`v2.1/checksums.sha256`](v2.1/checksums.sha256)） |
| v2 | 100k | 80k | 2026-12-29 | 正式版，由 v2.1 取代（模型相同） | [experiments/v2/EXPERIMENT.md](experiments/v2/EXPERIMENT.md)；聲庫包 `colamoon_v2.zip` 可下載（不在本倉庫內，雜湊值見 [`v2/checksums.sha256`](v2/checksums.sha256)） |

各版本差異見 [CHANGELOG.md](CHANGELOG.md)。

## 實驗紀錄

| 路徑 | 內容 |
|---|---|
| `experiments/v2.1/EXPERIMENT.md` | v2.1 紀錄：和 v2 的差異；統計圖和數據與 v2 相同 |
| `experiments/v2/EXPERIMENT.md` | v2 實驗紀錄：資料、訓練設定、結果、待辦 |
| `experiments/v2/*.svg`、`data/*.csv` | 訓練資料的統計圖和原始數據 |

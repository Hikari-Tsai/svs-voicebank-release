# 月洛櫻（luoying / ja-normal）

## 基本資料

| 項目 | 內容 |
|---|---|
| 聲庫名稱 | <!--v:bank.name-->月洛櫻<!--/v--> |
| 藝人（聲音提供） | [月洛櫻（luoying）](../ARTIST.md) |
| 製作方 | Hikari |
| 語言 | 日文 |
| 合成框架 | DiffSinger（acoustic + variance），OpenUtau 用 |
| 聲碼器 | `pc_nsf_hifigan 2025.02`（內建於聲庫包 `dsvocoder/`，CC BY-NC-SA 4.0；合成的作品不受其限制，聲庫包不得為它收費，見[第三方元件授權](../../../THIRD_PARTY_LICENSES.md)） |
| 作品商用 | 依藝人合約與[個別規約](TERMS.md) |
| 下載 | <!--v:bank.download-->[luoying_ja-normal_v1.1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/luoying-ja-normal-v1.1/luoying_ja-normal_v1.1.zip)（按下下載即表示同意使用規約）<!--/v--> |
| 安裝 | 見 [聲庫安裝教學](../../../docs/install-guide.md) |
| OpenUtau 歌手名 | `月洛櫻` |
| 可用音域 | 約 G3～D5（涵蓋 98% 的有效音高）；E5 以上資料很少 |

## 授權

使用範圍、來源標示格式和分潤規定，見本聲庫的[個別規約（TERMS.md）](TERMS.md)；共通禁止事項見[聲庫使用規約](../../../TERMS_OF_USE.md)。

| 項目 | 內容 |
|---|---|
| 委託單位 / 合約編號 | <!--v:artist.commissioner-->月洛櫻/蕾兒娛樂<!--/v--> / <!--v:artist.contract_id-->SVS-2026-LUOYING-001<!--/v--> |
| 授權期間 / 地區 | <!--v:bank.license_period_region-->不限期（可依共通條款第 10 條終止） / 全世界<!--/v--> |

## 技術規格

<!--auto:specs-->
| 項目 | v1.1 |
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
| 訓練步數（Acoustic / Variance） | 100k / 50k |
| 取樣率 / 梅爾頻帶數 | 44.1 kHz / 128 |
<!--/auto:specs-->

## 版本

| 版本 | acoustic | variance | 發佈日期 | 狀態 | 紀錄 |
|---|---|---|---|---|---|
| v1.1 | 100k | 50k | <!--v:bank.release_date-->2026-12-30<!--/v--> | <!--v:bank.status_note-->正式版<!--/v--> | [experiments/v1.1/EXPERIMENT.md](experiments/v1.1/EXPERIMENT.md)；聲庫包 `luoying_v1.1.zip` <!--v:bank.availability_text-->可下載<!--/v-->（不在本倉庫內，雜湊值見 [`v1.1/checksums.sha256`](v1.1/checksums.sha256)） |
| v1 | 100k | 50k | 2026-12-29 | 正式版，由 v1.1 取代（模型相同） | [experiments/v1/EXPERIMENT.md](experiments/v1/EXPERIMENT.md)；聲庫包 `luoying_v1.zip` 可下載（不在本倉庫內，雜湊值見 [`v1/checksums.sha256`](v1/checksums.sha256)） |

各版本差異見 [CHANGELOG.md](CHANGELOG.md)。

## 實驗紀錄

| 路徑 | 內容 |
|---|---|
| `experiments/v1.1/EXPERIMENT.md` | v1.1 紀錄：和 v1 的差異；統計圖和數據與 v1 相同 |
| `experiments/v1/EXPERIMENT.md` | v1 實驗紀錄：資料、訓練設定、結果、待辦 |
| `experiments/v1/*.svg`、`data/*.csv` | 訓練資料（1,476 句）的統計圖和原始數據 |
| `experiments/v1/report/` | 訓練前的資料集報告（移出可疑句子前的 1,531 句），原樣保存 |

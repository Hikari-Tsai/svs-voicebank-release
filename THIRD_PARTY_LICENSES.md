# 第三方元件授權

本文件列出訓練、匯出和使用聲庫時用到的第三方軟體與模型權重，以及它們的授權條件。
這裡的授權主要限制的是**如何散布聲庫包**。用聲庫合成的作品能不能商用，則由藝人合約決定，見第 2 節。

> [!NOTE]
> 授權資訊查詢日期：2026-12-08，來源是各專案的 GitHub LICENSE 和 release 頁面。
> 這是整理結果，不是法律意見。
> 上游專案可能更改授權，換新版元件時請重新確認。

## 1. 授權總覽

### 1-1 程式（不隨聲庫散布）

| 元件 | 用途 | 授權 | 商用 | 來源 |
|---|---|---|---|---|
| OpenUtau | 使用者端的合成軟體 | MIT | ✅ | [LICENSE.txt](https://github.com/openutau/OpenUtau/blob/master/LICENSE.txt) |
| DiffSinger（openvpi） | 訓練、匯出 | Apache-2.0 | ✅ | [LICENSE](https://github.com/openvpi/DiffSinger/blob/main/LICENSE) |
| MakeDiffSinger | 資料前處理 | BSD-3-Clause | ✅ | [LICENSE](https://github.com/openvpi/MakeDiffSinger/blob/main/LICENSE) |
| SingingVocoders | 聲碼器訓練 | MIT | ✅ | [LICENSE](https://github.com/openvpi/SingingVocoders/blob/main/LICENSE) |
| HubertFA | 音素對齊 | Apache-2.0 | ✅ | [repo](https://github.com/wolfgitpr/HubertFA) |
| RMVPE | 音高抽取 | Apache-2.0 | ✅ | [repo](https://github.com/yxlllc/RMVPE) |
| GAME | 推音符 | MIT | ✅ | [LICENSE](https://github.com/openvpi/GAME/blob/main/LICENSE) |

程式授權只規範程式本身，不主張用它訓練出來的模型權利。

### 1-2 模型權重

| 元件 | 用途 | 是否隨聲庫散布 | 授權 | 商用 | 來源 |
|---|---|---|---|---|---|
| **PC-NSF-HiFiGAN 44.1k 2025.02** | 聲碼器 | **是**（聲庫包的 `dsvocoder/`） | **CC BY-NC-SA 4.0** | 合成的作品：✅<br>散布權重：⚠️ 有條件 | [release](https://github.com/openvpi/vocoders/releases/tag/pc-nsf-hifigan-44.1k-hop512-128bin-2025.02)、[官方說明](https://openvpi.github.io/vocoders/) |
| NSF-HiFiGAN 44.1k 2024.02 | 訓練時 TensorBoard 試聽用 | 否 | CC BY-NC-SA 4.0 | 不散布，不影響 | [release](https://github.com/openvpi/vocoders/releases/tag/nsf-hifigan-44.1k-hop512-128bin-2024.02) |
| GAME-1.0-large | 推出訓練資料的音符 | 否（只用在前處理） | CC BY-NC-SA 4.0 | ⚠️ 風險低，未經官方確認 | [releases](https://github.com/openvpi/GAME/releases) |
| RMVPE 權重 | 音高抽取 | 否 | 發布頁未標示 | ⚠️ 待確認 | [releases](https://github.com/yxlllc/RMVPE/releases) |
| HubertFA 權重 | 音素對齊 | 否 | 發布頁未標示 | ⚠️ 待確認 | [releases](https://github.com/wolfgitpr/HubertFA/releases) |
| Whisper | 歌詞標註 | 否 | MIT | ✅ | [repo](https://github.com/openai/whisper) |

### 1-3 其他

| 元件 | 用途 | 狀態 |
|---|---|---|
| `dsdict.yaml`、`dictionary-ja.txt` | 日文音素字典（從 v1 沿用） | ⚠️ 來源待確認 |
| DiffSinger 日文音素器 | OpenUtau 內建 | MIT（屬於 OpenUtau） |

## 2. 對聲庫的影響

### 2-1 用聲庫合成的作品：不受聲碼器授權限制

[OpenVPI 官方頁面](https://openvpi.github.io/vocoders/)在 License 段落明文寫著：

> Synthesizing or producing commercial work with this vocoder is not constrained by the license

也就是說，**用這個聲碼器合成或製作商業作品，不受授權限制**。所以：

- 用聲庫製作的歌曲、錄音著作或影片，只要作品本身不包含聲碼器，**可以商業發行**。
- 作品**不需要**以 CC BY-NC-SA 釋出，也**不需要**標示 OpenVPI。
- 這和 CC 授權本身的適用範圍一致：CC 授權只在需要著作權許可時適用；合成出來的音訊不包含聲碼器權重，不是權重的改作。

作品能不能商用、怎麼分潤，**依藝人合約和各聲庫的個別規約**決定。

> [!IMPORTANT]
> 官方說明日後可能修改。2026-12-08 的頁面快照存在 [`docs/license-evidence/`](docs/license-evidence/)，雜湊值記在同一資料夾的 `SHA256SUMS`。

### 2-2 散布聲庫包：要遵守聲碼器的條件

聲庫包內建聲碼器權重時，散布聲庫包就是在散布聲碼器，要同時符合下列兩份文件。

**`dsvocoder/NOTICE.txt` 的再散布條款：**

1. 不得販售這個聲碼器，也不得因散布它而收取任何費用。
2. 必須附上 CC BY-NC-SA 4.0 授權連結或全文。
3. 必須附上 NOTICE，內容要包含提供者（OpenVPI Team）、授權和完整的致謝名單。
4. 如果微調或修改過權重，要註明改了什麼。

**官方頁面對商業產品的規定**（附在商業產品中，或由商業產品自動下載時）。以下事項必須在使用者**購買或訂閱之前**完成：

1. 告知使用者：這個聲碼器是以 CC BY-NC-SA 4.0 散布的非商用元件。
2. 提供聲碼器（或其微調版本）的下載頁連結。
3. 標示 OpenVPI 或 DiffSinger Community。

**實務上：**

- 免費提供聲庫包時：保留 `dsvocoder/` 裡的 `NOTICE.txt` 和 `STATEMENTS.txt`，不要刪除。
- 收費提供聲庫包時：
  - 最乾淨的做法是**聲庫包不內建聲碼器**，請使用者自己到官方頁面下載。
  - 如果要內建，收費對象只能是聲庫本身，不能為聲碼器收費，而且購買前要完成上面三項告知。
- 從 openvpi 的預訓練權重**微調**出來的聲碼器，仍然是衍生作品，散布時同樣受 NC-SA 限制。

### 2-3 前處理用到的非商用權重（風險低）

GAME-1.0-large（CC BY-NC-SA 4.0）推出的音符被當作訓練資料。它沒有像聲碼器那樣的官方說明。不過它和最後的作品隔了好幾層（推音符 → 訓練 variance 模型 → 合成），依照 2-1 的道理，風險很低。要完全排除，可以向 OpenVPI 確認。

GAME 的 README 另外規定：**未經本人同意，不得合成任何人的歌聲或語音**。本倉庫的聲庫都有藝人的正式委託，符合這項規定；委託合約要保存好，以備需要時證明。

## 3. 可以改進的做法

| 做法 | 說明 | 解決的問題 |
|---|---|---|
| 收費提供時，聲庫包不內建聲碼器 | 使用者自行到[官方頁面](https://openvpi.github.io/vocoders/)下載 | 2-2 |
| 從頭訓練自己的聲碼器 | 用 SingingVocoders（MIT）從頭訓練，**不從 openvpi 的預訓練權重開始**；訓練資料必須是有權利商用的音檔。詳見 [自製聲碼器計畫](docs/own-vocoder-plan.md) | 2-2，散布不再受限制 |
| 向 OpenVPI 確認 | 詢問 GAME 權重推出的音符拿來訓練，有沒有限制 | 2-3 |
| 音符改用人工標註，或用授權可商用的工具 | 下次訓練時避開 GAME 權重 | 2-3 |
| 確認 RMVPE、HubertFA 權重和字典的來源 | 聯絡作者，或改用授權明確的版本 | 1-2、1-3 的待確認項目 |

## 4. 各聲庫的現況

| 聲庫 | 版本 | 內建聲碼器 | 用聲庫製作的作品 | 聲庫包散布 |
|---|---|---|---|---|
| topa / ja-normal | v3 | PC-NSF-HiFiGAN 2025.02（CC BY-NC-SA 4.0） | ✅ 不受聲碼器授權限制，依藝人合約 | 免費提供：保留 NOTICE<br>收費提供：先移除聲碼器，或依 2-2 告知 |
| topa / ja-normal | v1、v2 | — | — | 不釋出（內部版本） |
| luoying / ja-normal | v1、v1.1 | PC-NSF-HiFiGAN 2025.02（CC BY-NC-SA 4.0） | ✅ 不受聲碼器授權限制，依藝人合約 | 免費提供：保留 NOTICE<br>收費提供：先移除聲碼器，或依 2-2 告知 |
| colamoon / zh-normal | v2、v2.1 | PC-NSF-HiFiGAN 2025.02（CC BY-NC-SA 4.0） | ✅ 不受聲碼器授權限制，依藝人合約 | 免費提供：保留 NOTICE<br>收費提供：先移除聲碼器，或依 2-2 告知 |
| colamoon / zh-normal | v1 | — | — | 未打包（內部版本） |
| yuyue / zh-normal | v1 | PC-NSF-HiFiGAN 2025.02（CC BY-NC-SA 4.0） | ✅ 不受聲碼器授權限制，依藝人合約 | 免費提供：保留 NOTICE<br>收費提供：先移除聲碼器，或依 2-2 告知 |

新增或更新聲庫時，請一併更新這張表。

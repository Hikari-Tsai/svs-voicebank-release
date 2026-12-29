<p align="center">
  <img src="assets/banner.svg" alt="SVS Voicebank Release：SVS 訓練聲庫儲存區" width="100%">
</p>

# <img src="assets/logo.svg" alt="" width="44" align="top"> SVS Voicebank Release

本倉庫用於**永久保存**已完成訓練的歌聲合成（Singing Voice Synthesis, SVS）聲庫。

> [!IMPORTANT]
> 本倉庫收錄的所有聲庫，皆為**藝人本人或其經紀單位正式委託**訓練之專案，
> 具有書面授權，**並非同人創作或二次創作**。
> 聲音與相關權利屬於原藝人及權利人，詳見下方〈授權與使用限制〉。
>
> 為了區分藝人本人與聲庫，每個聲庫都有自己的**聲庫角色**名稱，例如藝人「多帕」的聲庫是「犬音多帕」。
> 在 VTuber 圈，聲庫角色通常是藝人形象的**差分**或**色違**版本，讓觀眾一眼就能分辨是本人還是聲庫。

<!--auto:readme-notice-->
> [!NOTE]
> **聲庫包目前尚未提供下載。**
> 本倉庫目前只公開文件、使用規約、實驗紀錄和統計資料；聲庫包（zip、模型權重）不在倉庫內，也沒有其他下載管道。
> 開放下載的時間與方式另行公告。使用申請請洽藝人所屬的經紀團隊或所屬企業。
> 安裝方式已先整理在 [聲庫安裝教學](docs/install-guide.md)。
<!--/auto:readme-notice-->

---

## 目錄

- [什麼是聲庫](#什麼是聲庫)
- [倉庫用途](#倉庫用途)
- [聲庫一覽](#聲庫一覽)
- [目錄結構](#目錄結構)
- [授權與使用限制](#授權與使用限制)
- [新增聲庫流程](#新增聲庫流程)
- [發佈流程](#發佈流程)
- [版本與保存原則](#版本與保存原則)
- [大型檔案](#大型檔案)
- [聯絡窗口](#聯絡窗口)

---

## 什麼是聲庫

聲庫是一種「會唱歌的樂器」。

我們先請歌手錄下大量的演唱，再把這些聲音整理成聲庫。
作曲者在編曲軟體裡寫好旋律和歌詞，聲庫就會照著唱出來，
就像鋼琴依照琴譜彈奏一樣。

聲庫不會自己寫歌，也不會自己決定怎麼唱：
每一個音高、每一個字、每一處換氣，都由作曲者親手編排。
它和鋼琴、吉他一樣，是幫助創作者表達作品的工具。

> 技術上，現代的聲庫多半結合了傳統的聲音訊號處理（DSP）與神經網路，
> 讓合成的歌聲更自然；但它的角色始終是樂器，不會取代創作者。

## 倉庫用途

- 作為已交付聲庫的**正式歸檔處**，保留每一個釋出版本，不覆寫、不刪除。
- 記錄每個聲庫的委託來源、授權範圍、訓練設定與版本歷史，以便日後查核。
- 本倉庫**不是**公開散布管道。是否對外提供、提供給誰，依各聲庫的授權條件而定。

## 聲庫一覽

<!--auto:catalog-->
| 聲庫名稱 | 聲庫 ID | 藝人 | 委託單位 | 語言 | 合成框架 | 版本 | 規約 | 狀態 |
|---|---|---|---|---|---|---|---|---|
| [犬音多帕](voicebanks/topa/ja-normal/VOICEBANK.md) | `topa/ja-normal` | 多帕（topa） | 〈未定〉 | ja | DiffSinger | v2 | [個別規約](voicebanks/topa/ja-normal/TERMS.md) | 開發中（v2 尚未試唱評估）；**尚未提供下載** |
<!--/auto:catalog-->

> 此表由 `scripts/svsrel.py sync` 依 [`voicebanks.yaml`](voicebanks.yaml) 自動產生，請不要手動修改。

## 目錄結構

```
svs-voicebank-release/
├── README.md
├── LICENSE                          # 授權聲明：各部分適用哪份授權（自訂授權，非開源）
├── TERMS_OF_USE.md                  # 聲庫使用規約（共通條款）
├── THIRD_PARTY_LICENSES.md          # 第三方元件（聲碼器、訓練工具）的授權與商用限制
├── voicebanks.yaml                  # 所有未定參數與發佈設定（唯一的設定來源）
├── release-state.yaml               # 發佈狀態（tag、下載網址、雜湊值；由腳本產生）
├── scripts/svsrel.py                # 檢查、同步文件、一鍵發佈
├── docs/
│   ├── license-evidence/            # 上游授權說明的網頁快照（附日期與 SHA256SUMS）
│   ├── install-guide.md             # 聲庫安裝教學（OpenUtau）
│   └── own-vocoder-plan.md          # 自製可商用聲碼器的計畫
└── voicebanks/
    └── <artist-id>/                 # 藝人：小寫英數與連字號，例如 topa
        ├── ARTIST.md                # 藝人資料、委託單位、合約編號
        └── <voicebank-id>/          # 聲庫：<語言>-<音色>，例如 ja-normal
            ├── VOICEBANK.md         # 框架、音域、版本一覽
            ├── TERMS.md             # 個別規約：允許的用途、來源標示格式、分潤
            ├── CHANGELOG.md         # 各版本差異
            ├── experiments/         # 訓練實驗紀錄，每個版本一個子資料夾（v2/EXPERIMENT.md …）
            └── <version>/           # 釋出的成品，釋出後不再修改
                ├── release/         # 交付的聲庫包，原樣保存（例如 topa_v2.zip；不進 git）
                ├── dist/            # 發佈時產生的發行包（含規約；不進 git）
                ├── samples/         # 經權利人同意的試聽樣本（不進 git）
                └── checksums.sha256 # 所有檔案的雜湊值
```

`experiments/` 從訓練專案原樣複製過來，保留裡面的相對路徑，實驗紀錄裡的圖片和連結才不會失效。

**請勿**將下列內容放入本倉庫：

- 委託合約、授權書原件與實際合約編號（本倉庫只記錄內部參照編號 `SVS-<年>-<藝人>-<流水號>`，對照表另行保管）
- 藝人原始錄音素材與訓練資料集
- 藝人個人資料（身分證字號、聯絡方式等）

## 授權與使用限制

本倉庫採用**自訂授權**，不是開源專案；各部分適用哪份授權，見 [LICENSE](LICENSE)。聲庫的使用規定分成兩層：

- **[聲庫使用規約（共通條款）](TERMS_OF_USE.md)**：所有聲庫都適用，包括授權性質、來源標示、歌聲合成（SVS）標示、禁止事項（含政治、宗教等爭議性用途）、官方圖片的使用、下架與授權終止。
- **個別規約 `voicebanks/<藝人>/<聲庫>/TERMS.md`**：各聲庫允許哪些用途、來源標示的格式、是否分潤。

兩者有衝突時，以個別規約為準；書面合約另有約定的，以合約為準。

> [!IMPORTANT]
> 聲庫包內建的聲碼器（PC-NSF-HiFiGAN）採 **CC BY-NC-SA 4.0**：
> - **用聲庫合成的作品**（例如錄音著作產品）：依 OpenVPI 官方說明，不受聲碼器授權限制，能否商用依藝人合約決定。
> - **聲庫包本身**：不得為聲碼器收費。收費提供聲庫包前，要先移除聲碼器，或依規定在購買前告知。
>
> 詳見 [第三方元件授權](THIRD_PARTY_LICENSES.md)。

重點摘要如下：

1. **保留所有權利（All Rights Reserved）。** 本倉庫內容不採用任何開源授權，複製、散布或使用皆須事先取得授權。
2. **聲音權屬於藝人。** 聲庫重現的是藝人本人的聲音，其肖像權、人格權及相關權利歸藝人與權利人所有。
3. **僅限授權範圍內使用。** 使用對象、用途、期間與地區，以委託合約約定為準。
4. **禁止事項**（除非合約明文允許）：
   - 對外公開、轉傳或上架聲庫檔案
   - 以聲庫冒充藝人本人發言、演唱或代言
   - 製作政治、成人、仇恨、詐騙或其他可能損害藝人名譽的內容
   - 將聲庫、其產出或角色立繪用於 AI 訓練
   - 修改、拆解或再包裝後以其他名義散布
5. **授權終止。** 合約到期或終止時，該聲庫狀態改為「停用」，檔案依合約處理（保留歸檔或移除），並在 `CHANGELOG.md` 註記。

如發現疑似未經授權的使用或外流，請立即通知[聯絡窗口](#聯絡窗口)。

## 新增聲庫流程

1. 確認已取得藝人或經紀單位的**書面委託與授權**。
2. 在 [`voicebanks.yaml`](voicebanks.yaml) 新增藝人和聲庫：
   - `artists` 底下加上藝人，`contract_id` 依 `SVS-<年>-<藝人>-<流水號>` 編號。
   - `voicebanks` 底下加上聲庫，可以複製 `topa/ja-normal` 的設定再修改；`name` 填聲庫角色的名稱；還沒決定的值先填 `null`。
3. 建立 `voicebanks/<artist-id>/<voicebank-id>/<version>/`，把交付的聲庫包放進 `release/`；實驗紀錄放進同一個聲庫的 `experiments/`。
4. 複製 `voicebanks/topa/` 的 `ARTIST.md`、`VOICEBANK.md`、`TERMS.md`、`CHANGELOG.md` 作為範本，修改說明文字；`<!--v:…-->`、`<!--auto:…-->` 標記保留不動。
5. 確認聲庫包內建的聲碼器，以及訓練時用到的模型權重授權，更新 [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md) 第 4 節的表格。
6. 在 `CHANGELOG.md` 加上這個版本的段落（`## <版本>`），再依[發佈流程](#發佈流程)發佈。交付原檔的雜湊檔 `checksums.sha256` 會在發佈時自動產生；想先歸檔、暫不發佈時，自行產生：

   ```bash
   cd voicebanks/<artist-id>/<voicebank-id>/<version>
   find . -type f ! -name checksums.sha256 ! -path './dist/*' -exec sha256sum {} + > checksums.sha256
   ```

## 發佈流程

聲庫包上傳到 **GitHub Releases**，不放進 git。第一次使用前，先安裝 PyYAML（`py -m pip install pyyaml`）和 [GitHub CLI](https://cli.github.com/)，並執行 `gh auth login`。

**準備**：把交付的聲庫包放進 `<version>/release/`，填好 [`voicebanks.yaml`](voicebanks.yaml)，並在 `CHANGELOG.md` 寫好這個版本的段落。

```powershell
py scripts/svsrel.py check topa/ja-normal      # 一次列出所有還沒準備好的項目，不修改檔案
py scripts/svsrel.py publish topa/ja-normal    # 一鍵發佈
```

`publish` 會先做和 `check` 相同的檢查，有任何一項不通過就停止，不修改任何東西。通過後顯示摘要，輸入 `y` 才開始，接著自動完成：

1. **打包**：產生發行包 `dist/<聲庫>_<版本>.zip`。交付原檔的內容不變，另外加入 `LICENSE.txt`、`TERMS_OF_USE.md`、`TERMS.md`（已填入參數，連結改成 GitHub 網址）、`INSTALL.md`（安裝教學）和 `readme.txt`。
2. **上傳草稿**：建立 GitHub Release 草稿（tag 格式 `<藝人>-<聲庫>-<版本>`，例如 `topa-ja-normal-v2`），上傳發行包、兩份規約、安裝教學和 `SHA256SUMS`。
3. **更新文件並推送**：把所有文件換成「可下載」和下載連結，commit 並推送。尚未 commit 的設定、文件和這個聲庫資料夾的變更會一併 commit。
4. **公開 Release**：tag 指向剛推送的 commit。

- 中途失敗時，修正問題後重新執行同一個指令即可。
- 已公開的版本不會被覆寫；要修改內容，請改用新的版本號。
- 只有一個聲庫時，可以省略 `topa/ja-normal`。

想在公開前先看過草稿時，改用 `release`，確認後再執行 `publish`：

```powershell
py scripts/svsrel.py release topa/ja-normal    # 只建立草稿；加上 --dry-run 則只打包、不上傳
```

只修改了 `voicebanks.yaml`、還沒有要發佈時，執行 `py scripts/svsrel.py sync` 同步文件。

## 版本與保存原則

- 版本號採 [Semantic Versioning](https://semver.org/lang/zh-TW/)：
  - **MAJOR**：重新訓練、更換框架，或與舊版不相容
  - **MINOR**：新增音色、語言或功能，仍與舊版相容
  - **PATCH**：設定修正、小幅微調
- 已釋出的版本資料夾**唯讀**，任何修改都以新版本號發布。
- 不刪除歷史版本，也不改寫 Git 歷史（禁止 force push）；停用的版本在 `CHANGELOG.md` 標註原因。

## 大型檔案

git 只管理**文件、統計資料和小型程式**。下列檔案由 [`.gitignore`](.gitignore) 排除，不進版本控制：

| 類別 | 例子 |
|---|---|
| 聲庫包 | `release/` 資料夾、`*.zip`（實驗資料夾裡的 `*_stats.zip` 例外） |
| 模型權重 | `*.ckpt`、`*.pt`、`*.onnx`、`*.safetensors`、`checkpoints/`、`exports/` |
| 音檔 | `*.wav`、`*.flac`、`*.mp3` 等，包含 `samples/` 裡的試聽檔 |
| 訓練資料 | `*.lab`、`*.TextGrid`、`*.ds`、`raw/`、`binary/`、`transcriptions.csv`、切片和排除段落資料夾 |
| 訓練過程產物 | `logs/`、`*.log`、TensorBoard 事件檔 |

**保留在 git 的統計資料**：`experiments/` 裡的實驗紀錄（`EXPERIMENT.md`）、統計 CSV（例如 `data/segments.csv`）、圖表和統計程式。

**被排除的檔案怎麼保存**：

- 聲庫包和試聽檔只存在本機的工作目錄，請另外備份到 <!--v:repo.backup_location-->〈未定〉<!--/v-->。
- 每個版本的 `checksums.sha256` **要 commit**。從備份取回檔案後，在版本資料夾執行 `sha256sum -c checksums.sha256`，確認檔案沒有損壞或被改過。
- 訓練資料和 checkpoint 留在訓練主機上，位置記在各實驗紀錄的「檔案位置」附錄。

## 聯絡窗口

所有授權申請與聯絡事項，包括使用申請、商業授權、外流與侵權通報，**一律請洽藝人所屬的經紀團隊或所屬企業**。各藝人的所屬單位記在 `voicebanks/<藝人>/ARTIST.md`。

---

© 2026 各聲庫所屬藝人及其經紀單位；製作：Hikari. All rights reserved.
各聲庫之聲音權利歸屬原藝人及其權利人所有。

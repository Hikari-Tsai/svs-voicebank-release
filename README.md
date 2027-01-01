<p align="center">
  <img src="assets/banner.svg" alt="SVS Voicebank Release：SVS 訓練聲庫儲存區" width="100%">
</p>

# <img src="assets/logo.svg" alt="" width="44" align="top"> SVS Voicebank Release

## 🎵 免費聲庫（但不是開源，請見 [LICENSE](LICENSE)）

[LICENSE in English](LICENSE.en.txt)｜[日本語の LICENSE](LICENSE.ja.txt)

這裡收錄**真實藝人授權製作的歌聲合成聲庫**：認識每個聲庫、查看使用規約，並取得安裝說明。

🌐 **[前往介紹網頁](https://hikari-tsai.github.io/svs-voicebank-release/)**（[English](https://hikari-tsai.github.io/svs-voicebank-release/?lang=en)｜[日本語](https://hikari-tsai.github.io/svs-voicebank-release/?lang=ja)）

> [!IMPORTANT]
> 本倉庫收錄的所有聲庫，皆為**藝人本人或其經紀單位正式委託**製作，
> 具有書面授權，**並非同人創作或二次創作**。
> 聲音與相關權利屬於原藝人及權利人，詳見下方〈使用規則〉。
>
> 為了區分藝人本人與聲庫，每個聲庫都有自己的**聲庫角色**名稱，例如藝人「多帕」的聲庫是「犬音多帕」。
> 在 VTuber 圈，聲庫角色通常是藝人形象的**差分**或**色違**版本，讓觀眾一眼就能分辨是本人還是聲庫。

<!--auto:readme-notice-->
> [!NOTE]
> **已開放下載的聲庫，請見下方〈聲庫一覽〉。**
> 聲庫包放在 [GitHub Releases](https://github.com/Hikari-Tsai/svs-voicebank-release/releases)，不在倉庫內。
> 個人非商業使用免費，不需申請。
> **按下下載，即表示你已閱讀並同意 [LICENSE](LICENSE)、[聲庫使用規約](TERMS_OF_USE.md)和個別規約。**
> 安裝方式見 [聲庫安裝教學](docs/install-guide.md)。
<!--/auto:readme-notice-->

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

## 聲庫一覽

<!--auto:catalog-->
| 聲庫名稱 | 聲庫 ID | 藝人 | 委託單位 | 語言 | 合成框架 | 版本 | 規約 | 狀態 |
|---|---|---|---|---|---|---|---|---|
| [可樂月月](voicebanks/colamoon/zh-normal/VOICEBANK.md) | `colamoon/zh-normal` | 可樂月月（colamoon） | 可樂月月 | zh | DiffSinger | v2.1 | [個別規約](voicebanks/colamoon/zh-normal/TERMS.md)（[EN](voicebanks/colamoon/zh-normal/TERMS.en.md)｜[日本語](voicebanks/colamoon/zh-normal/TERMS.ja.md)） | 正式版；[**前往下載**](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/tag/colamoon-zh-normal-v2.1) |
| [月洛櫻](voicebanks/luoying/ja-normal/VOICEBANK.md) | `luoying/ja-normal` | 月洛櫻（luoying） | 月洛櫻/蕾兒娛樂 | ja | DiffSinger | v1.1 | [個別規約](voicebanks/luoying/ja-normal/TERMS.md)（[EN](voicebanks/luoying/ja-normal/TERMS.en.md)｜[日本語](voicebanks/luoying/ja-normal/TERMS.ja.md)） | 正式版；[**前往下載**](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/tag/luoying-ja-normal-v1.1) |
| [犬音多帕](voicebanks/topa/ja-normal/VOICEBANK.md) | `topa/ja-normal` | 多帕（topa） | 多帕 | ja | DiffSinger | v3 | [個別規約](voicebanks/topa/ja-normal/TERMS.md)（[EN](voicebanks/topa/ja-normal/TERMS.en.md)｜[日本語](voicebanks/topa/ja-normal/TERMS.ja.md)） | 正式版；**尚未提供下載**（發佈準備中） |
| [羽月](voicebanks/yuyue/zh-normal/VOICEBANK.md) | `yuyue/zh-normal` | 羽月（yuyue） | 羽月 | zh | DiffSinger | v1 | [個別規約](voicebanks/yuyue/zh-normal/TERMS.md)（[EN](voicebanks/yuyue/zh-normal/TERMS.en.md)｜[日本語](voicebanks/yuyue/zh-normal/TERMS.ja.md)） | 正式版；[**前往下載**](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/tag/yuyue-zh-normal-v1) |
<!--/auto:catalog-->

點聲庫名稱可以看詳細介紹。

## 怎麼使用

1. 先閱讀[聲庫使用規約](TERMS_OF_USE.md)（[English](TERMS_OF_USE.en.md)｜[日本語](TERMS_OF_USE.ja.md)）和該聲庫的個別規約。
2. 從聲庫一覽進入下載頁面。**按下下載，即表示你已閱讀並同意 [LICENSE](LICENSE)、聲庫使用規約和個別規約**；不同意請勿下載。
3. 依照[安裝教學](docs/install-guide.md)（[English](docs/install-guide.en.md)｜[日本語](docs/install-guide.ja.md)）安裝，就可以開始創作。

**個人非商業使用免費，不需申請。** 影片或直播的平台收益（廣告分潤、贊助），個別規約允許時也不需申請。其他商業用途，以及公司或團體的使用，請先洽藝人所屬的經紀團隊或所屬企業。

## 使用規則

聲庫重現的是藝人本人的聲音，請尊重藝人。以下是重點，完整內容以[聲庫使用規約](TERMS_OF_USE.md)和各聲庫的個別規約為準。

**請務必做到**

- 同意規約後再使用聲庫，並從官方管道下載。
- 發表作品時標示來源，並說明這是合成的歌聲，不是藝人本人演唱。

**請不要**

- 轉傳、分享或販售聲庫檔案。
- 冒充藝人本人發言、演唱或代言。
- 製作政治、成人、仇恨、詐騙，或其他可能損害藝人名譽的內容。
- 把聲庫、合成的歌聲或角色立繪用於 AI 訓練。

**歡迎創作同人圖**：以聲庫角色為題材重新創作，非營利並免費公開的，不需申請；個別規約允許平台收益的影片或直播，也可以使用。部分聲庫另有限制，請看該聲庫的個別規約。

本倉庫不是開源專案，保留所有權利，詳見 [LICENSE](LICENSE) 和[第三方元件授權](THIRD_PARTY_LICENSES.md)。

## 聯絡窗口

商業授權、公司或團體使用、擅自散布或侵權通報，**一律請洽藝人所屬的經紀團隊或所屬企業**。

<!--auto:contacts-->
| 藝人 | 官方網頁 | 聯絡窗口 |
|---|---|---|
| 可樂月月（colamoon） | https://lnk.bio/colamoonie | colamoonie@gmail.com |
| 月洛櫻（luoying） | https://portaly.cc/yueluoying | leorlive.project@gmail.com（經紀人） |
| 多帕（topa） | https://samoyedtopa1120-cmd.github.io/topa-homepage/ | samoyed.topa1120@gmail.com |
| 羽月（yuyue） | https://lit.link/zh-tw/yuyue1105 | yuyue0244@zerorealm.tw |
<!--/auto:contacts-->

## 維護指南

給維護者看的部署流程。所有指令都在 PowerShell 執行，並且先進到倉庫資料夾。

### 指令裡的變數

`<` 和 `>` 包起來的文字是**變數**，執行前要換成實際的值，`<`、`>` 也要一起刪掉。

| 變數 | 要填什麼 | 值的樣子 |
|---|---|---|
| `<藝人ID>` | 藝人的英文代號，也就是 `voicebanks/` 底下的資料夾名稱 | 小寫英文、數字和連字號 |
| `<聲庫ID>` | 聲庫的代號，也就是藝人資料夾底下的資料夾名稱 | `語言-唱法`，例如 `ja-normal` 是日文、標準唱法 |
| `<版本>` | 這次要發佈的版本號，要和 `artist.yaml` 的 `release.version` 相同 | `v1`、`v2` |
| `<藝人名稱>` | 藝人對外顯示的名稱，只有建立新聲庫時會用到 | 中文、日文或英文都可以 |
| `<專案檔>` | 試聽用的 OpenUtau 專案檔的完整路徑，只有製作試聽時會用到 | 結尾是 `.ustx`，前後的引號要保留 |

`<聲庫ID>` 裡的語言是聲庫唱的語言（`ja` 日文、`zh` 中文、`en` 英文），和規約是哪種語言無關。
`<藝人ID>` 和 `<聲庫ID>` 會用在資料夾、下載檔名和 Release 網址，**公開後不要再改**。

### 流程總覽

| 步驟 | 做什麼 | 指令 | 對外的影響 |
|---|---|---|---|
| 1 | 準備檔案 | 新聲庫才需要 `new` | 無，只在自己的電腦 |
| 2 | 填寫欄位 | `sync` | 無，只在自己的電腦 |
| 3 | 檢查 | `check` | 無，不修改檔案 |
| 4 | 推送文件和設定 | `git push` | 倉庫的文件會更新，聲庫還不能下載 |
| 5 | 預覽草稿 | `release` | 上傳草稿，只有維護者看得到 |
| 6 | 正式公開 | `publish` | **所有人都能下載**，發佈程式不會再覆寫這個版本 |

依你的情況選擇要做的步驟：

| 情況 | 要做的步驟 |
|---|---|
| 新藝人或新聲庫 | 步驟 1 到 6 全部做 |
| 現有聲庫出新版本 | 步驟 1 到 6，步驟 1 不用執行 `new` |
| 草稿有問題，要修改 | 修正後，從步驟 3 開始重做 |
| 聲庫已公開，只改文件或設定 | 修改後執行 `sync`，再做步驟 3 和 4；下載的檔案不會改變 |
| 聲庫已公開，要新增或更換試聽 | 步驟 2 的[試聽](#試聽選填)，再執行 `publish`；下載的檔案不會改變 |
| 規約改版，要更新已公開的 Release 頁面 | 先做步驟 3 和 4，再執行 `py scripts/svsrel.py update-terms`；聲庫 zip 不會改變 |

### 第一次使用：安裝工具

同一台電腦只要做一次。先安裝 [Git](https://git-scm.com/)、[Python](https://www.python.org/) 和 [GitHub CLI](https://cli.github.com/)，再執行：

```powershell
py -m pip install pyyaml
```

```powershell
gh auth login
```

### 步驟 1：準備檔案

**新藝人或新聲庫**：先從範本建立檔案。日文以外的聲庫，在最後加上 `--lang zh` 或 `--lang en`。

```powershell
py scripts/svsrel.py new <藝人ID>/<聲庫ID> --artist-name <藝人名稱>
```

**現有聲庫出新版本**：不用執行 `new`，直接在聲庫資料夾裡建立新的版本資料夾 `<版本>/release/`。

接著準備這些檔案，位置都在 `voicebanks/<藝人ID>/<聲庫ID>/` 底下：

| 檔案 | 要做什麼 |
|---|---|
| `<版本>/release/` | 放入聲庫 zip 檔 |
| `experiments/<版本>/data/` | 放入統計 CSV，用來產生統計報告和分佈圖 |
| `experiments/<版本>/EXPERIMENT.md` | 寫下訓練紀錄和試唱結果 |
| `CHANGELOG.md` | 新增 `## <版本>` 段落，寫下這版的差異 |
| `VOICEBANK.md` | 更新版本表 |

有統計 CSV 時，先產生分佈圖，草稿頁面才看得到圖：

```powershell
py scripts/dataset_charts.py charts voicebanks/<藝人ID>/<聲庫ID>/experiments/<版本>
```

聲庫一覽、下載連結、發佈日期和中英日三種語言的個別規約都會自動產生，**不要手動修改**。

### 步驟 2：填寫欄位

打開該藝人的 `voicebanks/<藝人ID>/artist.yaml`。每個欄位後面都有說明，`null` 代表還沒填；確定沒有的寫「無」，不要留 `null`。

| 分類 | 欄位 | 填寫重點 |
|---|---|---|
| 藝人 | `name_en`、`commissioner`、`website`、`contact` | `name_en` 是英文版顯示的名稱，聲庫也有同名欄位；網頁和聯絡窗口會公開，請先取得同意；`website` 也會寫進聲庫包，作為 OpenUtau「造訪歌手網站」的網址 |
| 聲庫 | `name`、`singer`、`phonemizer`、`range` | `singer` 要和聲庫包裡 `character.txt` 的名稱相同 |
| 狀態 | `status_note` | 會公開顯示，發佈前改掉「開發中」 |
| 權利 | `rights_holder`、`license_period_region` | 依委託合約填寫 |
| 圖片 | `image_owner`、`image_icon`、`image_portrait` | 檔名要和聲庫包裡的相同 |
| 規約 | `credit`、`credit_note`、`revenue_share`、`extra_restrictions` | 後三項要一起填 `_en`、`_ja` 譯文；寫「無」時不用 |
| 使用範圍 | `scope` 底下的各項 | 範本帶入的是建議值，請依合約確認；網頁會依這裡標示能不能商用 |
| 試聽 | `demo` 底下的 `ustx`、`start`、`end`、`title`、`credit` | 選填，不提供時 `ustx` 寫「無」；做法見[試聽](#試聽選填) |
| 發佈 | `release` 底下的 `version`、`source`、`package_root`、`asset` | 出新版本時 `version`、`source`、`asset` 要改，`credit` 裡的版本也要一起改；`package_root` 要和 zip 裡的資料夾同名，沿用舊版的名稱，使用者安裝時會直接覆蓋舊版 |

共用的 [`voicebanks.yaml`](voicebanks.yaml) 平常不用改，只有這些情況例外：

- 法務審閱完成後，把 `legal_reviewed` 改成 `true`。
- 修改[聲庫使用規約](TERMS_OF_USE.md)後，更新規約版本，以及[英文版](TERMS_OF_USE.en.md)和[日文版](TERMS_OF_USE.ja.md)。

修改 [LICENSE](LICENSE) 時，也要更新開頭的版本日期，以及[英文版](LICENSE.en.txt)和[日文版](LICENSE.ja.txt)；修改[安裝教學](docs/install-guide.md)時，要一起修改[英文版](docs/install-guide.en.md)和[日文版](docs/install-guide.ja.md)。

填好後存檔，再同步到各文件：

```powershell
py scripts/svsrel.py sync
```

**成功會看到**：`已更新：` 和被更新的檔案清單。

#### 試聽（選填）

發佈程式可以用 OpenUtau 把一段歌渲染成 mp3，放在網頁的聲庫卡片上試聽。除了發佈程式原本的工具，這台電腦還要安裝 [OpenUtau](https://github.com/openutau/OpenUtau/releases)（Windows 版）和 [ffmpeg](https://ffmpeg.org/)：

```powershell
winget install Gyan.FFmpeg
```

1. 在 OpenUtau 編好歌並存檔。專案裡原本選哪個歌手都可以，渲染時會自動換成這個聲庫；歌詞和音素器要符合聲庫的語言。
2. 把專案檔複製到聲庫的 `demo` 資料夾，檔名統一用 `demo.ustx`。先建立資料夾：

   ```powershell
   New-Item -ItemType Directory -Force voicebanks/<藝人ID>/<聲庫ID>/demo
   ```

   再複製檔案。要更換試聽時，重新執行這一行就會蓋掉舊的專案檔：

   ```powershell
   Copy-Item -LiteralPath "<專案檔>" -Destination voicebanks/<藝人ID>/<聲庫ID>/demo/demo.ustx
   ```

   複製過去的檔案只留在自己的電腦，不會推送。之後在 OpenUtau 修改了原本的專案，要再複製一次。
3. 填寫 `artist.yaml` 的 `demo`：`ustx` 填 `demo/demo.ustx`，`start` 和 `end` 填要試聽的秒數，`title` 填曲名，`credit` 填詞曲作者和授權依據。`pitch` 決定滑音和抖音怎麼唱：
   - `聲庫`（預設）：由聲庫自己預測，聽得出這位歌手的唱法，專案裡調好的音高曲線不會採用。
   - `專案`：照專案檔裡調好的音高曲線唱。
4. 渲染並試聽：

   ```powershell
   py scripts/svsrel.py demo <藝人ID>/<聲庫ID>
   ```

**成功會看到**：`試聽：site/demos/<藝人ID>-<聲庫ID>.mp3` 和長度。

- 試聽會公開在網頁上。**請使用自己的創作、已進入公有領域的歌，或已取得詞曲公開授權的歌**；翻唱別人的歌，即使免費也需要授權。
- `publish` 會自動檢查：專案、範圍或聲庫有改變就重新渲染，沒有改變就沿用。渲染失敗時會停下來，不會公開任何東西。
- 聲庫已經公開時，也可以只補上試聽：填好後執行 `publish`，下載的檔案不會改變。

### 步驟 3：檢查

```powershell
py scripts/svsrel.py check <藝人ID>/<聲庫ID>
```

**成功會看到**：`<藝人ID>/<聲庫ID> <版本> 可以發佈`。後面會附上 `publish` 指令，但先不要執行，請接著做步驟 4 和 5。

沒通過時，會一次列出所有要處理的項目：

| 顯示的內容 | 意思 | 怎麼做 |
|---|---|---|
| `提醒` | 不會擋下發佈，但公開後看得到 | 確認是不是刻意的 |
| `尚未填寫` | 欄位是 `null`、文件還有〈請填寫〉，或缺少譯文 | 依訊息指出的檔案和欄位補上 |
| `找不到交付原檔` | zip 不在 `source` 寫的位置 | 確認檔名和資料夾 |
| `CHANGELOG.md 沒有…的段落` | 缺少這個版本的更新紀錄 | 新增 `## <版本>` |
| `有和發佈無關的未 commit 變更` | 程式、範本或其他聲庫的檔案還沒 commit | 先做步驟 4，再檢查一次 |
| `本地落後遠端` | GitHub 上有較新的內容 | 執行 `git pull --ff-only` |

程式只能檢查有沒有填，**無法判斷內容對不對**。權利人、分潤、使用範圍和圖片檔名，請自己再核對一次。

### 步驟 4：推送文件和設定

草稿頁面的規約連結和分佈圖都讀取 GitHub 上的檔案，所以要先推送，再建立草稿。

```powershell
git add -A
```

```powershell
git status -s
```

確認清單裡沒有合約、個人資料等不該公開的檔案，再繼續：

```powershell
git commit -m "Prepare <藝人ID>/<聲庫ID> <版本>"
```

```powershell
git push origin main
```

**成功會看到**：最後一行是 `main -> main`。聲庫 zip 不會被推送，下一步才會上傳。

### 步驟 5：預覽草稿

```powershell
py scripts/svsrel.py release <藝人ID>/<聲庫ID>
```

這個指令會打包聲庫並上傳成草稿，檔案較大時需要等一段時間。

**成功會看到**：`草稿已建立，只有你看得到`。

打開 [Releases 頁面](https://github.com/Hikari-Tsai/svs-voicebank-release/releases)，點進標示 **Draft** 的項目，逐項確認：

- [ ] 標題、版本和中英日說明正確。
- [ ] 規約連結都能打開，三種語言的內容正確。
- [ ] 分佈圖有顯示出來。
- [ ] 最上方的下載按鈕有顯示檔案大小。按鈕要等正式公開後才能下載，草稿階段請從頁面最下方的附件下載。
- [ ] 來源標示、聯絡窗口和官方網頁正確。
- [ ] 下載 zip，拖進 OpenUtau 後可以安裝，歌手名稱和圖片正確，而且能正常唱歌。

- **發現問題**：修正後從步驟 3 重做，新的草稿會覆蓋舊的，不用先刪除。
- **全部正確**：直接做步驟 6。這時本機有些文件會顯示「發佈準備中」，這是正常的，不用自己 commit。

> 只想在自己的電腦測試打包、不上傳，可以在指令最後加上 `--dry-run`。

### 步驟 6：正式公開

> [!WARNING]
> **公開後任何人都能下載，發佈程式也不會覆寫已公開的版本。** 要修改聲庫內容，請用新的版本號重新發佈。
>
> 這是本倉庫的規則，不是 GitHub 的限制，目的是避免同一個版本號出現不同的檔案，並讓 SHA-256 和隨附的規約可以追溯。只有兩種情況可以修改已公開的頁面：Release 說明的錯字，直接在 GitHub 頁面按 Edit 修改；規約改版，用 `update-terms` 更新規約附件和說明。

```powershell
py scripts/svsrel.py publish <藝人ID>/<聲庫ID>
```

1. 程式會再檢查一次，並列出會一起 commit 和推送的內容。
2. 看到 `確定執行？[y/N]` 時，輸入 `y` 開始；輸入其他內容就會取消，不會修改任何東西。
3. 接著自動打包、重新上傳、更新並推送文件和介紹網頁（包含立繪），最後公開 Release，畫面會顯示 `[1/4]` 到 `[4/4]`。

**成功會看到**：`發佈完成：` 和下載頁網址。用沒有登入 GitHub 的瀏覽器打開網址，確認看得到頁面，也能下載。

**中途失敗**：不要刪除檔案，修正問題後重新執行同一個指令即可。

授權文件、統計圖和其他細節，見[完整維護指南](docs/maintainer-guide.md)。

---

© 2026 各聲庫所屬藝人及其經紀單位；製作：Hikari. All rights reserved.
各聲庫之聲音權利歸屬原藝人及其權利人所有。

# 維護指南

給維護者看的技術文件：目錄結構、新增與發佈聲庫的流程、版本與檔案保存原則。一般介紹見 [README](../README.md)。

- [倉庫用途](#倉庫用途)
- [目錄結構](#目錄結構)
- [授權文件的關係](#授權文件的關係)
- [新增聲庫流程](#新增聲庫流程)
- [發佈流程](#發佈流程)
- [統計資料與分佈圖](#統計資料與分佈圖)
- [版本與保存原則](#版本與保存原則)
- [大型檔案](#大型檔案)

## 倉庫用途

- 作為已交付聲庫的**正式歸檔處**，保留每一個釋出版本，不覆寫、不刪除。
- 記錄每個聲庫的委託來源、授權範圍、訓練設定與版本歷史，以便日後查核。
- 公開後的聲庫透過 GitHub Releases 免費提供給個人使用；是否公開、開放哪些用途，依各聲庫的委託合約而定。

## 目錄結構

```
svs-voicebank-release/
├── README.md
├── LICENSE                          # 授權聲明：各部分適用哪份授權（自訂授權，非開源）
├── LICENSE.en.txt、.ja.txt          # 授權聲明的英文、日文參考譯文
├── TERMS_OF_USE.md                  # 聲庫使用規約（共通條款）
├── TERMS_OF_USE.en.md、.ja.md       # 共通條款的英文、日文參考譯文
├── THIRD_PARTY_LICENSES.md          # 第三方元件（聲碼器、訓練工具）的授權與商用限制
├── voicebanks.yaml                  # 所有藝人共用的設定：規約參數、使用範圍的項目
├── release-state.yaml               # 發佈狀態（tag、下載網址、雜湊值；由腳本產生）
├── scripts/svsrel.py                # 檢查、同步文件、一鍵發佈
├── scripts/render_demo/             # 用 OpenUtau 把 ustx 渲染成網頁的試聽 mp3
├── site/                            # 介紹網頁（GitHub Pages）；聲庫清單、立繪和試聽由發佈程式更新
├── .github/workflows/pages.yml      # site/ 有變更時，自動更新線上的網頁
├── scripts/site_gifs.py             # 產生網頁的 GIF 動畫，只有要改動畫時才需要
├── scripts/dataset_charts.py        # 由統計 CSV 產生分佈圖（音域、音素、五十音、中文音節）
├── docs/
│   ├── license-evidence/            # 上游授權說明的網頁快照（附日期與 SHA256SUMS）
│   ├── install-guide.md、.en.md、.ja.md  # 聲庫安裝教學（OpenUtau）
│   ├── maintainer-guide.md          # 維護指南（本文件）
│   └── own-vocoder-plan.md          # 自製可商用聲碼器的計畫
├── templates/voicebank/             # 新增藝人用的範本（不含任何藝人的資料）
└── voicebanks/
    └── <artist-id>/                 # 藝人：小寫英數與連字號，例如 topa
        ├── artist.yaml              # 這位藝人的專屬設定：藝人資料、各聲庫的授權與發佈設定
        ├── ARTIST.md                # 藝人資料、委託單位、合約編號
        └── <voicebank-id>/          # 聲庫：<語言>-<音色>，例如 ja-normal
            ├── VOICEBANK.md         # 框架、音域、版本一覽
            ├── TERMS.md、.en.md、.ja.md  # 個別規約（自動產生）：允許的用途、來源標示格式、分潤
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

## 授權文件的關係

- **[共通條款](../TERMS_OF_USE.md)**：所有聲庫都適用。有[英文](../TERMS_OF_USE.en.md)和[日文](../TERMS_OF_USE.ja.md)參考譯文，以中文版為準。
  修改共通條款時，要一起更新兩份譯文，再把譯文開頭的 `<!--translated-from:版本-->` 改成新的規約版本；版本不一致時，發佈前檢查會擋下。
  同時更新 `voicebanks.yaml` 的 `terms.version` 和 `terms.updated`（公告日），並在三份條款最後的〈修訂紀錄〉寫下改了什麼。已發佈的聲庫從公告日起適用新版，個別規約的生效日會自動改成公告日。
  推送後執行 `py scripts/svsrel.py update-terms`，更新所有已公開 Release 的規約附件，並在頁面加上規約更新的提示；聲庫 zip 和雜湊值不會改變。只想更新一個聲庫時，在後面加上 `<藝人ID>/<聲庫ID>`；加上 `--dry-run` 則只列出會更新的檔案。
- **[授權聲明](../LICENSE)**：說明各部分適用哪份授權。有[英文](../LICENSE.en.txt)和[日文](../LICENSE.ja.txt)參考譯文，以中文版為準。
  修改時要更新開頭的「版本」日期，並同步更新兩份譯文和譯文開頭的版本；不一致時，發佈前檢查會擋下。
- **個別規約 `voicebanks/<藝人ID>/<聲庫ID>/TERMS.md`**：各聲庫允許的用途、來源標示格式和分潤。
  中文、英文（`TERMS.en.md`）和日文（`TERMS.ja.md`）三個版本都由 `sync`、`new` 和發佈指令自動產生，**請不要直接修改**：
  - 個別聲庫的內容改 `artist.yaml`。自由填寫的欄位要一起填 `_en`、`_ja` 翻譯，例如 `revenue_share_en`。
  - 使用範圍的固定用語，翻譯在 `voicebanks.yaml` 的 `translations`。
  - 所有聲庫共用的條文改 [`templates/voicebank/bank/`](../templates/voicebank/bank/) 的三份範本。
  - 缺少翻譯時，發佈前檢查會列出來。

兩者有衝突時，以個別規約為準；書面合約另有約定的，以合約為準。合約到期或終止時，該聲庫狀態改為「停用」，檔案依合約處理（保留歸檔或移除），並在 `CHANGELOG.md` 註記。

README 的聲庫一覽由 `py scripts/svsrel.py sync` 依各藝人的 `artist.yaml` 自動產生，請不要手動修改。

> [!IMPORTANT]
> 聲庫包內建的聲碼器（PC-NSF-HiFiGAN）採 **CC BY-NC-SA 4.0**：
> - **用聲庫合成的作品**（例如錄音著作產品）：依 OpenVPI 官方說明，不受聲碼器授權限制，能否商用依藝人合約決定。
> - **聲庫包本身**：不得為聲碼器收費。收費提供聲庫包前，要先移除聲碼器，或依規定在購買前告知。
>
> 詳見 [第三方元件授權](../THIRD_PARTY_LICENSES.md)。

## 新增聲庫流程

1. 確認已取得藝人或經紀單位的**書面委託與授權**。
2. **一律從範本建立**，不要複製其他藝人的檔案，避免把別人的授權內容帶過去：

   ```powershell
   py scripts/svsrel.py new <藝人ID>/<聲庫ID> --artist-name <藝人名稱> --bank-name <聲庫角色名稱>
   ```

   - 日文以外的聲庫加上 `--lang zh` 或 `--lang en`；`--bank-name` 省略時和藝人同名。
   - 同一位藝人要增加聲庫時，用同一個藝人 ID 再執行一次，會加進原本的 `artist.yaml`，不影響既有設定。
   - 範本在 [`templates/voicebank/`](../templates/voicebank/)，修改範本只影響之後新增的藝人。
3. 填寫 `artist.yaml` 裡的 `null` 和各文件的〈請填寫〉。範本帶入的使用範圍是建議值，額外限制預設為「無」，請依這位藝人的合約確認。
4. 把交付的聲庫包放進 `<version>/release/`，統計 CSV 放進 `experiments/<version>/data/`。
5. 確認聲庫包內建的聲碼器，以及訓練時用到的模型權重授權，更新 [`THIRD_PARTY_LICENSES.md`](../THIRD_PARTY_LICENSES.md) 第 4 節的表格。
6. 在 `CHANGELOG.md` 加上這個版本的段落（`## <版本>`），再依[發佈流程](#發佈流程)發佈。交付原檔的雜湊檔 `checksums.sha256` 會在發佈時自動產生；想先歸檔、暫不發佈時，自行產生：

   ```bash
   cd voicebanks/<artist-id>/<voicebank-id>/<version>
   find . -type f ! -name checksums.sha256 ! -path './dist/*' -exec sha256sum {} + > checksums.sha256
   ```

## 發佈流程

欄位怎麼填、檢查訊息的意思，以及草稿要確認哪些項目，見 [README 的維護指南](../README.md#維護指南)；這裡說明指令背後做的事。

聲庫包上傳到 **GitHub Releases**，不放進 git。第一次使用前，先安裝 PyYAML（`py -m pip install pyyaml`）和 [GitHub CLI](https://cli.github.com/)，並執行 `gh auth login`。

**準備**：把交付的聲庫包放進 `<version>/release/`，填好該藝人的 `artist.yaml`，並在 `CHANGELOG.md` 寫好這個版本的段落。

```powershell
py scripts/svsrel.py check <藝人ID>/<聲庫ID>      # 一次列出所有還沒準備好的項目，不修改檔案
py scripts/svsrel.py demo <藝人ID>/<聲庫ID>       # 選用：只渲染試聽，先在自己的電腦聽
py scripts/svsrel.py publish <藝人ID>/<聲庫ID>    # 一鍵發佈
```

`publish` 會先做和 `check` 相同的檢查，有任何一項不通過就停止，不修改任何東西。通過後顯示摘要，輸入 `y` 才開始，接著自動完成：

1. **打包**：產生發行包 `dist/<聲庫>_<版本>.zip`。除了把 `character.txt` 的 `web=`（OpenUtau「造訪歌手網站」的網址）改成 `artist.yaml` 的 `website`，交付原檔的內容不變；另外加入中英日三種語言的 `LICENSE`、`TERMS_OF_USE`、`TERMS`（已填入參數，連結改成 GitHub 網址）和 `INSTALL`（安裝教學），以及`STATS.md`（統計報告）和 `readme.txt`。
2. **上傳草稿**：建立 GitHub Release 草稿（tag 格式 `<藝人ID>-<聲庫ID>-<版本>`，例如 `artist-ja-normal-v1`），上傳發行包、中英日三種語言的共通條款和個別規約、安裝教學、統計報告和 `SHA256SUMS`。
3. **更新文件並推送**：把所有文件換成「可下載」和下載連結，commit 並推送。尚未 commit 的設定、文件和這個聲庫資料夾的變更會一併 commit。
4. **公開 Release**：tag 指向剛推送的 commit。

- 統計報告由 `experiments/<版本>/data/` 的 `segments.csv`、`pitch_distribution.csv` 和 `phoneme_distribution.csv` 自動產生；缺少時會提醒，並略過這份報告。
- 分佈圖也會在發佈時由 CSV 自動產生，見[統計資料與分佈圖](#統計資料與分佈圖)。
- Release 頁面最上方會自動加上下載按鈕（Shields.io），直接連到聲庫 zip；草稿階段連結還不能用，公開後才會生效。
- Release 頁面的說明會自動產生中文、英文和日文版本，並直接顯示分佈圖。
- 有設定試聽（`artist.yaml` 的 `demo`）時，打包前會先檢查：OpenUtau 專案、範圍、音高來源、聲庫或渲染程式有改變，就重新渲染 `site/demos/<藝人ID>-<聲庫ID>.mp3`，和文件一起推送；網頁只顯示已公開聲庫的試聽。做法見 [README 的「試聽」](../README.md#試聽選填)。
- 渲染是在 OpenUtau 開啟視窗之前，用它自己的程式庫完成，不會動到使用者的 OpenUtau 設定、歌手和快取。OpenUtau 更新後如果不相容，會停下來並顯示原因；這時可以把 `demo.ustx` 暫時改成「無」。
- 中途失敗時，修正問題後重新執行同一個指令即可。
- 發佈程式不會覆寫已公開的聲庫 zip；要修改內容，請改用新的版本號。這是本倉庫的規則，不是 GitHub 的限制。唯一的例外是規約：改版後用 `update-terms` 更新附件和說明。
- 只有一個聲庫時，可以省略 `<藝人ID>/<聲庫ID>`。

想在公開前先看過草稿時，改用 `release`，確認後再執行 `publish`：

```powershell
py scripts/svsrel.py release <藝人ID>/<聲庫ID>    # 只建立草稿；加上 --dry-run 則只打包、不上傳
```

只修改了設定檔、還沒有要發佈時，執行 `py scripts/svsrel.py sync` 同步文件。

## 統計資料與分佈圖

CSV 放在 `experiments/<版本>/data/`，圖片（SVG）產生在 `experiments/<版本>/`。[`scripts/dataset_charts.py`](../scripts/dataset_charts.py) 不需要安裝套件，也可以單獨執行：

```powershell
py scripts/dataset_charts.py stats <transcriptions.csv> --lang ja --out voicebanks/<藝人ID>/<聲庫ID>/experiments/<版本>/data
py scripts/dataset_charts.py charts voicebanks/<藝人ID>/<聲庫ID>/experiments/<版本>
```

第一行由訓練用的 `transcriptions.csv` 產生所有統計 CSV（中文聲庫用 `--lang zh`，音素採 opencpop-extension 字典）；第二行由 CSV 產生圖片。

| 圖片 | 使用的 CSV |
|---|---|
| `pitch_range.svg` 音域分佈 | `pitch_hist.csv`，沒有時用 `pitch_distribution.csv` |
| `phoneme_counts.svg` 音素分佈 | `phoneme_stats.csv`，沒有時用 `phoneme_distribution.csv` |
| `kana_coverage.svg` 五十音覆蓋（日文） | `kana_stats.csv` |
| `syllable_coverage.svg` 音節覆蓋（中文，聲母 × 韻母，標注音和拼音） | `syllable_stats.csv` |

diffsinger-autopipe 的 `dataset_stats.py` 產生的 `pitch_hist.csv`、`phoneme_stats.csv`、`kana_stats.csv` 可以直接放進 `data/` 使用。

## 介紹網頁

線上網址：<https://hikari-tsai.github.io/svs-voicebank-release/>。網頁放在 [`site/`](../site/)，是純靜態的 HTML、CSS 和 JavaScript，內容有中、英、日三種語言，切換語言完全在瀏覽器裡進行，不會重新載入頁面。推送到 `main` 後，GitHub Actions 會自動更新線上的網頁。

**發佈新聲庫時不用另外處理網頁**，`publish` 會自動更新並推送：

| 檔案 | 內容 | 誰更新 |
|---|---|---|
| `site/voicebanks.js` | 聲庫清單、發佈日期、音域圖資料、用途標示、來源標示格式、規約和 Release 連結 | `sync`、`release`、`publish` 自動產生，不要手動修改 |
| `site/voicebanks/` | 立繪，取自聲庫包裡 `image_portrait` 指定的檔案 | 同上 |
| `site/index.html`、`site/app.js` | 介紹文字；中文在前者，英文和日文在後者 | 手動修改，三種語言要一起改 |
| `site/engines.js`、`site/logos/` | 歌聲合成軟體比較表和各家標誌 | 手動修改；價格和功能會變動，修改後要更新裡面的 `checked` 年月 |
| `site/uses.js` | 〈這樣用可以嗎？〉的情境、答案和依據條號 | 手動修改；共通條款的內容或條號有變時，三種語言要一起改 |
| `site/specs.js` | 「技術規格」每一項 ⓘ 的白話說明 | 手動修改；新增規格項目時，三種語言都要加上 |
| `site/gif/` | GIF 動畫和靜態圖 | 執行 `py scripts/site_gifs.py`（需要 Pillow） |

- 下載按鈕一律連到 Release 頁面，不直接連到 zip，讓使用者先看到規約。
- **立繪在聲庫正式公開後才會放上網頁**；尚未公開的聲庫只顯示名稱和基本資料。
- **技術規格**寫在 `artist.yaml` 的 `specs`，`sync` 會產生聲庫說明頁的表格和網站上收合的「技術規格」（中、英、日）。寫 `null` 的項目不會顯示。
  - 主幹、音長預測、參數量和訓練步數，請查訓練資料夾 `checkpoints/<模型>/config.yaml` 和模型檔。
  - 編碼器寬度、音素數、合併的音素、聲碼器、移調範圍、取樣率和頻帶數，`check` 會和聲庫包核對，不一致就不能發佈。
  - 出新版本時記得一起更新。
- **每個聲庫的用途標示**（非商業作品、平台收益、商業發行）由發佈程式從 `artist.yaml` 的 `scope` 判斷：「允許…」顯示「可以」，「需…同意」或「需…授權」顯示「需取得授權」，「不允許」顯示「不可以」。看不出來的寫法，`check` 會提醒，也不能發佈。
- 規約內容有變時，記得檢查網頁上的〈使用規則〉和 `site/uses.js` 是否也要修改。
- **〈DiffSinger 是什麼？〉**其中「可以調整的地方」寫的是目前聲庫實際提供的參數：性別（GENC）和速度（VELC），沒有氣聲、張力這類參數。**之後的聲庫如果在訓練時加入這些參數，要改這一段**（三種語言）。
  - 判斷方式：看聲庫包最外層的 `dsconfig.yaml`。`use_key_shift_embed` 是性別，`use_speed_embed` 是速度；`use_energy_embed`、`use_breathiness_embed`、`use_voicing_embed`、`use_tension_embed` 分別是力度、氣聲、發聲、張力。
  - 論文、作者和授權的資料來自 [arXiv 2105.02446](https://arxiv.org/abs/2105.02446) 和 [OpenVPI 版的 README](https://github.com/openvpi/DiffSinger)。
  - 三張示意圖是直接寫在 `site/index.html` 的 SVG，顏色由 `site/style.css` 的 `.chain` 指定。第一張圖的虛線是拍點，黃色是提前的子音；後兩張圖的子音位置和它對齊，要改得三張一起改。
  - 這一區把 Variance 模型叫「唱法模型」、Acoustic 模型叫「聲學模型」，說明裡附了英文名稱；「技術規格」仍用英文名稱。
  - 聲碼器那一欄寫了名稱、版本、連結和授權，以及「錄音累積滿 80 小時就訓練自己的聲碼器」。換聲碼器或改計畫時要一起改（三種語言）。
- 上方選單有八個項目，視窗寬度在 1359px 以下時會換到第二列。再增加項目時，要用三種語言檢查會不會擠到右邊的按鈕；日文的選單文字最長。
- 字體從 Google Fonts 載入，都採用 SIL Open Font License。只會載入目前語言需要的字體，設定在 `site/index.html` 開頭。
  - **海報字 WDXL Lubrifont**（中文和英文是 TC 版，日文是 JP N 版）只用在最重要的地方：首頁大標題、各區的大標題、聲庫名稱、步驟數字和左上角的站名。它造型強，用多了不好讀，新增內容時不要用在小標題或內文。它只有一種粗細，字比較窄，所以字級比其他標題大很多。
  - **其他文字**（小標題、內文、按鈕、選單、立繪旁的側標）：中文和英文是昭源環方（Chiron GoRound TC），日文是 Zen Maru Gothic。
  - 改首頁大標題的文字時，要一起調整 `site/style.css` 裡 `.hero h1` 的字級：中文是八個字排滿一行，手機是每行四個字。
- **配色**是白紙和墨色，加上印刷的青、洋紅、黃三個原色，寫在 `site/style.css` 開頭；綠和紅只用在「可以」和「不可以」。其他顏色來自各聲庫的**代表色**，用在立繪的底色、音域圖和音域工具。新增聲庫時，在 `site/style.css` 開頭加一行 `[data-bank=<藝人ID>-<聲庫ID>]{--voice:<顏色>}`，顏色請和藝人確認，並且要深到白字看得清楚（對比 4.5 以上）；沒寫的聲庫用灰色。
- GIF 動畫由 `site/style.css` 的濾鏡改成單色，每一步依序是青、洋紅、黃，圖檔本身沒有改；鋼琴捲簾和頻譜的顏色寫在 `site/app.js`，要和 `site/style.css` 開頭的顏色一致。
- 在自己的電腦預覽：用瀏覽器打開 `site/index.html`。

## 版本與保存原則

- 版本號採 [Semantic Versioning](https://semver.org/lang/zh-TW/)：
  - **MAJOR**：重新訓練、更換框架，或與舊版不相容
  - **MINOR**：新增音色、語言或功能，仍與舊版相容
  - **PATCH**：設定修正、小幅微調
- 已釋出的版本資料夾**唯讀**，任何修改都以新版本號發布。
- 不刪除歷史版本，也不改寫 Git 歷史（禁止 force push）；停用的版本在 `CHANGELOG.md` 標註原因。

## 大型檔案

git 只管理**文件、統計資料和小型程式**。下列檔案由 [`.gitignore`](../.gitignore) 排除，不進版本控制：

| 類別 | 例子 |
|---|---|
| 聲庫包 | `release/` 資料夾、`*.zip`（實驗資料夾裡的 `*_stats.zip` 例外） |
| 模型權重 | `*.ckpt`、`*.pt`、`*.onnx`、`*.safetensors`、`checkpoints/`、`exports/` |
| 音檔 | `*.wav`、`*.flac`、`*.mp3` 等，包含 `samples/` 裡的試聽檔（網頁用的 `site/demos/*.mp3` 例外） |
| OpenUtau 專案 | `*.ustx` |
| 訓練資料 | `*.lab`、`*.TextGrid`、`*.ds`、`raw/`、`binary/`、`transcriptions.csv`、切片和排除段落資料夾 |
| 訓練過程產物 | `logs/`、`*.log`、TensorBoard 事件檔 |

**保留在 git 的統計資料**：`experiments/` 裡的實驗紀錄（`EXPERIMENT.md`）、統計 CSV（例如 `data/segments.csv`）、圖表和統計程式。

**被排除的檔案怎麼保存**：

- 聲庫包、`samples/` 的試聽檔和 OpenUtau 專案只存在本機的工作目錄，請另外備份到 <!--v:repo.backup_location-->〈未定〉<!--/v-->。
- 每個版本的 `checksums.sha256` **要 commit**。從備份取回檔案後，在版本資料夾執行 `sha256sum -c checksums.sha256`，確認檔案沒有損壞或被改過。
- 訓練資料和 checkpoint 留在訓練主機上，位置記在各實驗紀錄的「檔案位置」附錄。

# 聲庫安裝教學（OpenUtau）

**語言**：繁體中文｜[English](install-guide.en.md)｜[日本語](install-guide.ja.md)

<!--auto:install-notice-->
> [!IMPORTANT]
> 各聲庫的下載連結見下方表格。**按下下載，即表示你已閱讀並同意 [LICENSE](../LICENSE)、[聲庫使用規約](../TERMS_OF_USE.md)和個別規約；不同意請勿下載。**
<!--/auto:install-notice-->

使用前請先閱讀 [聲庫使用規約](../TERMS_OF_USE.md)。

## 安裝步驟

1. **安裝 OpenUtau**
   到 [OpenUtau Releases](https://github.com/openutau/OpenUtau/releases) 下載**最新版本**。一般 Windows 電腦選 `OpenUtau-win-x64.zip`，解壓後執行 `OpenUtau.exe`。

2. **安裝聲庫**
   把聲庫的 zip 檔**拖進 OpenUtau 視窗**，依畫面指示完成。

3. **選擇歌手**
   新增專案，在軌道標頭選擇：
   - 歌手：聲庫名稱，例如 `Topa_ja_v3`
   - 音素器：日文選 **DIFFS JA**，中文選 **DIFFS ZH**

4. **試唱**
   在音符上輸入歌詞（日文用平假名），按空白鍵播放。

完成。

## 如果聲庫不出聲

| 狀況 | 處理方式 |
|---|---|
| 跳出錯誤或沒有聲音 | 更新到最新版 OpenUtau |
| 提示缺少聲碼器 | 到 [OpenVPI 聲碼器 Releases](https://github.com/openvpi/vocoders/releases) 下載聲庫 `dsconfig.yaml` 中 `vocoder` 指定的 `.oudep` 檔，拖進 OpenUtau 視窗安裝 |
| OpenUtau 打不開或出現音素錯誤 | 安裝 [Visual C++ 可轉散發套件](https://learn.microsoft.com/cpp/windows/latest-supported-vc-redist)（x64） |
| 渲染很慢 | 在**工具 → 偏好設定 → 渲染**改用顯示卡（DirectML），或調低 DiffSinger 渲染步數 |

## 各聲庫說明

<!--auto:install-table-->
| 聲庫 | 歌手名稱 | 音素器 | 聲碼器 | 建議音域 | 下載 |
|---|---|---|---|---|---|
| [可樂月月](../voicebanks/colamoon/zh-normal/VOICEBANK.md) | `可樂月月` | DIFFS ZH | 內建，不需另外安裝 | G3～C5 | [colamoon_zh-normal_v2.1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/colamoon-zh-normal-v2.1/colamoon_zh-normal_v2.1.zip)（按下下載即表示同意使用規約） |
| [月洛櫻](../voicebanks/luoying/ja-normal/VOICEBANK.md) | `月洛櫻` | DIFFS JA | 內建，不需另外安裝 | G3～D5 | [luoying_ja-normal_v1.1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/luoying-ja-normal-v1.1/luoying_ja-normal_v1.1.zip)（按下下載即表示同意使用規約） |
| [犬音多帕(暫)](../voicebanks/topa/ja-normal/VOICEBANK.md) | `多帕` | DIFFS JA | 內建，不需另外安裝 | G3～F5 | 尚未提供下載（發佈準備中） |
| [羽月](../voicebanks/yuyue/zh-normal/VOICEBANK.md) | `羽月` | DIFFS ZH | 內建，不需另外安裝 | A3～C5 | [yuyue_zh-normal_v1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/yuyue-zh-normal-v1/yuyue_zh-normal_v1.zip)（按下下載即表示同意使用規約） |
<!--/auto:install-table-->

## 發表作品時

依個別規約的格式標示來源，例如：`Vocal：犬音多帕 SVS 聲庫（Topa_ja_v3 / DiffSinger）`，並讓聽眾知道這是合成的歌聲，不是藝人本人演唱。

---

參考：赤松 Akamatsu〈[声库使用方法](https://my.feishu.cn/wiki/Gx0GwvwknirVLTkPyzDc6Rtrnxb)〉、[OpenUtau Wiki](https://github.com/openutau/OpenUtau/wiki/Getting-Started)

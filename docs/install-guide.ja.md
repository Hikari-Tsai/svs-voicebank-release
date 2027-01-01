# 歌声ライブラリのインストール方法（OpenUtau）

**言語**：[繁體中文](install-guide.md)｜[English](install-guide.en.md)｜日本語

<!--auto:install-notice-->
> [!IMPORTANT]
> ダウンロードリンクは下の表にあります。**ダウンロードした時点で、[LICENSE](../LICENSE.ja.txt)、[利用規約](../TERMS_OF_USE.ja.md)、個別規約を読み、同意したものとみなします。同意しない場合はダウンロードしないでください。**
<!--/auto:install-notice-->

ご利用の前に、[歌声ライブラリ利用規約](../TERMS_OF_USE.ja.md)をお読みください。

## インストール手順

1. **OpenUtau をインストールする**
   [OpenUtau Releases](https://github.com/openutau/OpenUtau/releases) から**最新版**をダウンロードします。一般的な Windows パソコンでは `OpenUtau-win-x64.zip` を選び、解凍して `OpenUtau.exe` を実行します。

2. **ライブラリをインストールする**
   ライブラリの zip ファイルを **OpenUtau のウィンドウへドラッグ**し、画面の指示に従います。

3. **シンガーを選択する**
   新しいプロジェクトを作成し、トラックヘッダーで次の項目を選択します。
   - シンガー：下の表にあるシンガー名
   - 音素器（Phonemizer）：日本語は **DIFFS JA**、中国語は **DIFFS ZH**

4. **試しに歌わせる**
   ノートに歌詞を入力し（日本語はひらがな）、スペースキーを押して再生します。

これで完了です。

## 音が出ないとき

| 症状 | 対処方法 |
|---|---|
| エラーが表示される、または音が出ない | OpenUtau を最新版に更新する |
| ボコーダーがないと表示される | [OpenVPI のボコーダー Releases](https://github.com/openvpi/vocoders/releases) から、ライブラリの `dsconfig.yaml` の `vocoder` に指定された `.oudep` ファイルをダウンロードし、OpenUtau のウィンドウへドラッグしてインストールする |
| OpenUtau が起動しない、または音素器のエラーが出る | [Visual C++ 再頒布可能パッケージ](https://learn.microsoft.com/cpp/windows/latest-supported-vc-redist)（x64）をインストールする |
| レンダリングが非常に遅い | **ツール → 環境設定 → レンダリング**でグラフィックボード（DirectML）に切り替えるか、DiffSinger のレンダリングステップ数（Render Steps）を下げる |

## 各ライブラリの情報

<!--auto:install-table-->
| ライブラリ | シンガー名 | 音素器 | ボコーダー | 推奨音域 | ダウンロード |
|---|---|---|---|---|---|
| [可樂月月](../voicebanks/colamoon/zh-normal/VOICEBANK.md) | `可樂月月` | DIFFS ZH | 内蔵（別途インストール不要） | G3～C5 | [colamoon_zh-normal_v2.1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/colamoon-zh-normal-v2.1/colamoon_zh-normal_v2.1.zip)（ダウンロードした時点で規約に同意したものとみなします） |
| [月洛櫻](../voicebanks/luoying/ja-normal/VOICEBANK.md) | `月洛櫻` | DIFFS JA | 内蔵（別途インストール不要） | G3～D5 | [luoying_ja-normal_v1.1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/luoying-ja-normal-v1.1/luoying_ja-normal_v1.1.zip)（ダウンロードした時点で規約に同意したものとみなします） |
| [犬音多帕(暫)](../voicebanks/topa/ja-normal/VOICEBANK.md) | `多帕` | DIFFS JA | 内蔵（別途インストール不要） | G3～F5 | 未公開（公開準備中） |
| [羽月](../voicebanks/yuyue/zh-normal/VOICEBANK.md) | `羽月` | DIFFS ZH | 内蔵（別途インストール不要） | A3～C5 | [yuyue_zh-normal_v1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/yuyue-zh-normal-v1/yuyue_zh-normal_v1.zip)（ダウンロードした時点で規約に同意したものとみなします） |
<!--/auto:install-table-->

## 作品を公開するとき

個別規約に定められた形式でクレジットを表記してください（例：`Vocal：犬音多帕 SVS 聲庫（Topa_ja_v3 / DiffSinger）`）。また、合成音声であり、アーティスト本人の歌唱ではないことが視聴者に伝わるようにしてください。

---

参考：赤松 Akamatsu「[声库使用方法](https://my.feishu.cn/wiki/Gx0GwvwknirVLTkPyzDc6Rtrnxb)」（中国語）、[OpenUtau Wiki](https://github.com/openutau/OpenUtau/wiki/Getting-Started)

# Voicebank Installation Guide (OpenUtau)

**Language**: [繁體中文](install-guide.md) | English | [日本語](install-guide.ja.md)

<!--auto:install-notice-->
> [!IMPORTANT]
> Download links are in the table below. **By downloading, you confirm that you have read and agree to the [LICENSE](../LICENSE.en.txt), the [Terms of Use](../TERMS_OF_USE.en.md) and the voicebank-specific terms. If you do not agree, do not download.**
<!--/auto:install-notice-->

Please read the [Voicebank Terms of Use](../TERMS_OF_USE.en.md) before use.

## Installation

1. **Install OpenUtau**
   Download the **latest version** from [OpenUtau Releases](https://github.com/openutau/OpenUtau/releases). On most Windows computers, choose `OpenUtau-win-x64.zip`, unzip it and run `OpenUtau.exe`.

2. **Install the voicebank**
   **Drag the voicebank zip file into the OpenUtau window** and follow the on-screen instructions.

3. **Select the singer**
   Create a new project, then choose the following in the track header:
   - Singer: the singer name shown in the table below
   - Phonemizer: **DIFFS JA** for Japanese, **DIFFS ZH** for Chinese

4. **Try it out**
   Enter lyrics on the notes (use hiragana for Japanese) and press the space bar to play.

That's it.

## If There Is No Sound

| Problem | Solution |
|---|---|
| An error appears, or there is no sound | Update OpenUtau to the latest version |
| OpenUtau reports a missing vocoder | Go to [OpenVPI vocoder releases](https://github.com/openvpi/vocoders/releases), download the `.oudep` file named under `vocoder` in the voicebank's `dsconfig.yaml`, and drag it into the OpenUtau window |
| OpenUtau does not start, or shows a phonemizer error | Install the [Visual C++ Redistributable](https://learn.microsoft.com/cpp/windows/latest-supported-vc-redist) (x64) |
| Rendering is very slow | In **Tools → Preferences → Rendering**, switch to your graphics card (DirectML) or lower the DiffSinger render steps |

## Voicebanks

<!--auto:install-table-->
| Voicebank | Singer name | Phonemizer | Vocoder | Recommended range | Download |
|---|---|---|---|---|---|
| [Cola Moon](../voicebanks/colamoon/zh-normal/VOICEBANK.md) | `可樂月月` | DIFFS ZH | Built in; no separate installation needed | G3～C5 | [colamoon_zh-normal_v2.1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/colamoon-zh-normal-v2.1/colamoon_zh-normal_v2.1.zip) (by downloading, you agree to the terms) |
| [Luoying](../voicebanks/luoying/ja-normal/VOICEBANK.md) | `月洛櫻` | DIFFS JA | Built in; no separate installation needed | G3～D5 | [luoying_ja-normal_v1.1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/luoying-ja-normal-v1.1/luoying_ja-normal_v1.1.zip) (by downloading, you agree to the terms) |
| [Topa](../voicebanks/topa/ja-normal/VOICEBANK.md) | `多帕` | DIFFS JA | Built in; no separate installation needed | G3～F5 | Not available yet (release in preparation) |
| [Yuyue](../voicebanks/yuyue/zh-normal/VOICEBANK.md) | `羽月` | DIFFS ZH | Built in; no separate installation needed | A3～C5 | [yuyue_zh-normal_v1.zip](https://github.com/Hikari-Tsai/svs-voicebank-release/releases/download/yuyue-zh-normal-v1/yuyue_zh-normal_v1.zip) (by downloading, you agree to the terms) |
<!--/auto:install-table-->

## When You Publish a Work

Credit the voicebank in the format given in its voicebank-specific terms, for example `Vocal：犬音多帕 SVS 聲庫（Topa_ja_v3 / DiffSinger）`, and let listeners know that the vocals are synthesized and not sung by the artist.

---

References: Akamatsu (赤松), [声库使用方法](https://my.feishu.cn/wiki/Gx0GwvwknirVLTkPyzDc6Rtrnxb) (in Chinese); [OpenUtau Wiki](https://github.com/openutau/OpenUtau/wiki/Getting-Started)

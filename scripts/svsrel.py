#!/usr/bin/env python3
"""svsrel：聲庫發佈工具。

共用設定在 voicebanks.yaml，各藝人和聲庫的設定在 voicebanks/<藝人>/artist.yaml；發佈狀態由本工具寫在 release-state.yaml。

用法（只有一個聲庫時，<藝人>/<聲庫> 可以省略）：
    py scripts/svsrel.py check   [<藝人>/<聲庫>]      檢查能不能發佈，一次列出所有問題
    py scripts/svsrel.py publish [<藝人>/<聲庫>]      一鍵發佈：檢查、打包、上傳、更新文件、commit、推送、公開
        --yes                不詢問，直接發佈
    py scripts/svsrel.py update-terms [<藝人>/<聲庫>] 規約改版後，更新已公開 Release 的規約附件和說明；不動聲庫 zip
        --yes                不詢問，直接更新
        --dry-run            只列出會更新的檔案，不上傳
    py scripts/svsrel.py new <藝人>/<聲庫> --artist-name <藝人名稱>   從 templates/voicebank 新增藝人或聲庫
    py scripts/svsrel.py sync                         把 YAML 的值同步到各 Markdown 和網頁，並產生三種語言的個別規約
    py scripts/svsrel.py release [<藝人>/<聲庫>]      只打包並建立 GitHub Release 草稿，不公開
        --allow-incomplete   還有未定參數時仍繼續（只警告）
        --dry-run            只打包，不上傳、不改發佈狀態

publish 中途失敗時，修正問題後重新執行同一個指令即可。

Markdown 中由本工具管理的區塊：
    <!--v:路徑-->值<!--/v-->                 單一值，例如 <!--v:terms.takedown_days-->7<!--/v-->
    <!--auto:名稱--> ... <!--/auto:名稱-->     整段產生的表格（見 BLOCKS）
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath
from urllib.parse import quote

try:
    import yaml
except ModuleNotFoundError:
    sys.exit("缺少 PyYAML，請先執行：py -m pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dataset_charts  # noqa: E402  同資料夾的產圖程式
import render_demo  # noqa: E402  同資料夾的試聽渲染程式
CONFIG = ROOT / "voicebanks.yaml"
STATE = ROOT / "release-state.yaml"
UNSET = "〈未定〉"
SKIP_DIRS = {".git", "experiments", "license-evidence", "dist", "templates"}
TEMPLATE = ROOT / "templates" / "voicebank"

INLINE_RE = re.compile(r"<!--v:([\w.]+)-->(.*?)<!--/v-->")
BLOCK_RE = re.compile(r"(<!--auto:([\w-]+)-->\n)(.*?)(<!--/auto:\2-->)", re.S)


# ---------------------------------------------------------------- 讀寫設定

def load() -> tuple[dict, dict]:
    cfg = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    cfg["artists"], cfg["voicebanks"] = {}, {}
    for path in sorted(ROOT.glob("voicebanks/*/artist.yaml")):
        data, artist_id = yaml.safe_load(path.read_text(encoding="utf-8")) or {}, path.parent.name
        if not data.get("artist"):
            die(f"{path.relative_to(ROOT).as_posix()} 缺少 artist 區塊")
        cfg["artists"][artist_id] = data["artist"]
        for name, bank in (data.get("voicebanks") or {}).items():
            cfg["voicebanks"][f"{artist_id}/{name}"] = {"artist": artist_id, **bank}
    state = {}
    if STATE.exists():
        state = yaml.safe_load(STATE.read_text(encoding="utf-8")) or {}
    return cfg, state


def save_state(state: dict) -> None:
    header = "# 由 scripts/svsrel.py 自動產生，請不要手動修改。\n"
    body = yaml.safe_dump(state, allow_unicode=True, sort_keys=True)
    STATE.write_text(header + body, encoding="utf-8", newline="\n")


def die(msg: str) -> None:
    print(f"錯誤：{msg}", file=sys.stderr)
    sys.exit(1)


def run(*cmd: str, check: bool = True, capture: bool = True) -> subprocess.CompletedProcess:
    """執行外部指令（git、gh）。check=True 時，失敗就停止並顯示原因。"""
    try:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=capture, text=True, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        die(f"找不到指令 {cmd[0]}，請先安裝")
    if check and r.returncode != 0:
        detail = (r.stderr or r.stdout or "").strip()
        die(f"{' '.join(cmd[:3])} 失敗" + (f"：{detail}" if detail else ""))
    return r


# ---------------------------------------------------------------- 工具函式

def fmt(value) -> str:
    if value is None:
        return UNSET
    if value is True:
        return "允許"
    if value is False:
        return "不允許"
    return str(value)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def bank_dir(bank_id: str) -> Path:
    return ROOT / "voicebanks" / bank_id


def tag_for(bank_id: str, version: str) -> str:
    return f"{bank_id.replace('/', '-')}-{version}"


def gh_repo(cfg: dict) -> str:
    return f"{cfg['repo']['owner']}/{cfg['repo']['name']}"


def blob_url(cfg: dict, relpath: str) -> str:
    r = cfg["repo"]
    return f"https://github.com/{r['owner']}/{r['name']}/blob/{r['branch']}/{relpath}"


def download_url(cfg: dict, tag: str, asset: str) -> str:
    return f"https://github.com/{gh_repo(cfg)}/releases/download/{tag}/{asset}"


def release_url(cfg: dict, tag: str) -> str:
    return f"https://github.com/{gh_repo(cfg)}/releases/tag/{tag}"


def rel(from_file: Path, target: str) -> str:
    """從 from_file 所在資料夾到 repo 內 target 的相對路徑（posix）。"""
    return PurePosixPath(os.path.relpath(ROOT / target, from_file.parent).replace("\\", "/")).as_posix()


def get_bank(cfg: dict, bank_id: str) -> dict:
    bank = cfg.get("voicebanks", {}).get(bank_id)
    if bank is None:
        die(f"{artist_config(bank_id)} 裡沒有聲庫 {bank_id}")
    return bank


def artist_config(bank_id: str) -> str:
    """這個聲庫的設定檔（相對於根目錄）。"""
    return f"voicebanks/{bank_id.split('/')[0]}/artist.yaml"


def pick_bank(cfg: dict, bank_id: str | None) -> str:
    if bank_id:
        get_bank(cfg, bank_id)
        return bank_id
    banks = list(cfg.get("voicebanks", {}))
    if len(banks) != 1:
        die("請指定聲庫：" + "、".join(banks))
    return banks[0]


# ---------------------------------------------------------------- 計算欄位

def bank_view(cfg: dict, state: dict, bank_id: str) -> dict:
    bank = dict(get_bank(cfg, bank_id))
    rel_cfg = bank.get("release", {})
    st = state.get(bank_id, {})
    status = st.get("status", "unreleased")
    if status == "public":
        bank["download"] = f"[{st['asset']}]({st['url']})（按下下載即表示同意使用規約）"
        bank["availability"] = f"[**前往下載**]({release_url(cfg, st['tag'])})"
        bank["availability_text"] = "可下載"
    elif status == "draft":
        bank["download"] = "尚未提供下載（發佈準備中）"
        bank["availability"] = "**尚未提供下載**（發佈準備中）"
        bank["availability_text"] = "尚未提供下載"
    else:
        bank["download"] = "尚未提供下載"
        bank["availability"] = "**尚未提供下載**"
        bank["availability_text"] = "尚未提供下載"
    bank["version"] = st.get("version", rel_cfg.get("version"))
    # 所有日期一律採用 release 日期：執行 release 建立 GitHub Release 的那一天
    released = st.get("released_at") or st.get("built_at") or st.get("updated_at")
    if status == "public":
        bank["release_date"] = released or UNSET
    elif status == "draft":
        bank["release_date"] = f"{released}（草稿，尚未公開）"
    else:
        bank["release_date"] = "未發佈"
    # 規約生效日：未指定固定日期時，等於 release 日期
    eff = cfg["terms"].get("effective_date")
    if eff and eff != "auto":
        bank["terms_effective_date"] = str(eff)
    elif released and status in ("public", "draft"):
        updated = fmt(cfg["terms"].get("updated") or "")
        # 規約在聲庫發佈之後才修改時，新版從公告日起適用（共通條款第 13 條）
        bank["terms_effective_date"] = f"{updated}（規約公告日）" if updated > str(released) else f"{released}（本聲庫 release 日）"
    else:
        bank["terms_effective_date"] = "本聲庫 release 日"
    return bank


LICENSE_FILES = {"zh": "LICENSE", "en": "LICENSE.en.txt", "ja": "LICENSE.ja.txt"}
INSTALL_GUIDES = {"zh": "install-guide.md", "en": "install-guide.en.md", "ja": "install-guide.ja.md"}  # 在 docs/
INSTALL_ASSETS = {"zh": "INSTALL.md", "en": "INSTALL.en.md", "ja": "INSTALL.ja.md"}
TERMS_TRANSLATIONS = {"en": "TERMS_OF_USE.en.md", "ja": "TERMS_OF_USE.ja.md"}  # 共通條款的參考譯文


def terms_view(cfg: dict) -> dict:
    terms = dict(cfg["terms"])
    eff = terms.get("effective_date")
    if eff == "auto":
        terms["effective_date_text"] = "各聲庫的 release 日（見各聲庫個別規約）"
        terms["effective_date_text_en"] = "the release date of each voicebank (see the voicebank-specific terms)"
        terms["effective_date_text_ja"] = "各ライブラリのリリース日（各ライブラリの個別規約を参照）"
        if terms.get("updated"):
            day = fmt(terms["updated"])
            terms["effective_date_text"] += f"；更早發佈的聲庫，自 {day} 公告日起適用"
            terms["effective_date_text_en"] += f"; for voicebanks released earlier, {day}, the date this version was announced"
            terms["effective_date_text_ja"] += f"。それより前に公開したライブラリには、公表日の {day} から適用"
    else:
        terms["effective_date_text"] = fmt(eff)
        terms["effective_date_text_en"] = terms["effective_date_text_ja"] = fmt(eff)
    return terms


def resolve(path: str, ctx: dict):
    root, *rest = path.split(".")
    if root not in ctx or ctx[root] is None:
        raise KeyError(path)
    value = ctx[root]
    for part in rest:
        if not isinstance(value, dict) or part not in value:
            raise KeyError(path)
        value = value[part]
    return value


def context_for(md: Path, cfg: dict, state: dict) -> dict:
    ctx = {"repo": cfg["repo"], "terms": terms_view(cfg), "artist": None, "bank": None,
           "_artist_id": None, "_bank_id": None}
    parts = md.relative_to(ROOT).parts
    if len(parts) >= 3 and parts[0] == "voicebanks":
        artist_id = parts[1]
        ctx["_artist_id"] = artist_id
        ctx["artist"] = cfg.get("artists", {}).get(artist_id)
        if len(parts) >= 4:
            bank_id = f"{parts[1]}/{parts[2]}"
            if bank_id in cfg.get("voicebanks", {}):
                ctx["_bank_id"] = bank_id
                ctx["bank"] = bank_view(cfg, state, bank_id)
    return ctx


# ---------------------------------------------------------------- 產生表格

def block_catalog(md: Path, cfg: dict, state: dict, ctx: dict) -> str:
    lines = ["| 聲庫名稱 | 聲庫 ID | 藝人 | 委託單位 | 語言 | 合成框架 | 版本 | 規約 | 狀態 |",
             "|---|---|---|---|---|---|---|---|---|"]
    for bank_id in cfg.get("voicebanks", {}):
        b = bank_view(cfg, state, bank_id)
        a = cfg["artists"][b["artist"]]
        vb = rel(md, f"voicebanks/{bank_id}/VOICEBANK.md")
        terms = rel(md, f"voicebanks/{bank_id}/TERMS.md")
        lines.append(f"| [{fmt(b.get('name'))}]({vb}) | `{bank_id}` | {fmt(a['display_name'])} | {fmt(a.get('commissioner'))} "
                     f"| {fmt(b.get('language'))} | {fmt(b.get('framework'))} | {fmt(b['version'])} "
                     f"| [個別規約]({terms})（[EN]({terms[:-3]}.en.md)｜[日本語]({terms[:-3]}.ja.md)） | {fmt(b.get('status_note'))}；{b['availability']} |")
    return "\n".join(lines) + "\n"


INSTALL_TEXT = {
    "zh": {"head": "| 聲庫 | 歌手名稱 | 音素器 | 聲碼器 | 建議音域 | 下載 |",
           "closed": "> [!NOTE]\n> **聲庫包目前尚未提供下載。** 本教學供日後開放下載時使用。\n",
           "open": "> [!IMPORTANT]\n> 各聲庫的下載連結見下方表格。**按下下載，即表示你已閱讀並同意 [LICENSE](../LICENSE)、"
                   "[聲庫使用規約](../TERMS_OF_USE.md)和個別規約；不同意請勿下載。**\n"},
    "en": {"head": "| Voicebank | Singer name | Phonemizer | Vocoder | Recommended range | Download |",
           "closed": "> [!NOTE]\n> **The voicebanks are not available for download yet.** This guide is for use once they are released.\n",
           "open": "> [!IMPORTANT]\n> Download links are in the table below. **By downloading, you confirm that you have read and agree to "
                   "the [LICENSE](../LICENSE.en.txt), the [Terms of Use](../TERMS_OF_USE.en.md) and the voicebank-specific terms. "
                   "If you do not agree, do not download.**\n",
           "public": "[{asset}]({url}) (by downloading, you agree to the terms)", "draft": "Not available yet (release in preparation)",
           "unreleased": "Not available yet"},
    "ja": {"head": "| ライブラリ | シンガー名 | 音素器 | ボコーダー | 推奨音域 | ダウンロード |",
           "closed": "> [!NOTE]\n> **ライブラリはまだダウンロードできません。** 本ガイドは公開後にご利用ください。\n",
           "open": "> [!IMPORTANT]\n> ダウンロードリンクは下の表にあります。**ダウンロードした時点で、[LICENSE](../LICENSE.ja.txt)、"
                   "[利用規約](../TERMS_OF_USE.ja.md)、個別規約を読み、同意したものとみなします。同意しない場合はダウンロードしないでください。**\n",
           "public": "[{asset}]({url})（ダウンロードした時点で規約に同意したものとみなします）", "draft": "未公開（公開準備中）",
           "unreleased": "未公開"},
}


def guide_lang(md: Path) -> str:
    return next((lang for lang, name in INSTALL_GUIDES.items() if name == md.name), "zh")


def block_install_table(md: Path, cfg: dict, state: dict, ctx: dict) -> str:
    lang = guide_lang(md)
    words, table = INSTALL_TEXT[lang], cfg.get("translations") or {}
    lines = [words["head"], "|---|---|---|---|---|---|"]
    for bank_id in cfg.get("voicebanks", {}):
        b = bank_view(cfg, state, bank_id)
        vb = rel(md, f"voicebanks/{bank_id}/VOICEBANK.md")
        if lang != "zh":
            st = state.get(bank_id, {})
            b["download"] = words[st.get("status", "unreleased")].format(asset=st.get("asset"), url=st.get("url"))
            b["vocoder"] = (table.get(fmt(b.get("vocoder"))) or {}).get(lang) or b.get("vocoder")
            if lang == "en":
                b["name"] = english_name(cfg, bank_id, b["name"])
            b["range"] = BANK_TERMS_TEXT[lang]["unset"] if b.get("range") is None else b["range"]
        lines.append(f"| [{fmt(b.get('name'))}]({vb}) | `{fmt(b.get('singer'))}` | {fmt(b.get('phonemizer'))} "
                     f"| {fmt(b.get('vocoder'))} | {fmt(b.get('range'))} | {b['download']} |")
    return "\n".join(lines) + "\n"


def block_artist_banks(md: Path, cfg: dict, state: dict, ctx: dict) -> str:
    artist_id = ctx["_artist_id"]
    lines = ["| 聲庫名稱 | 聲庫 ID | 語言 | 框架 | 最新版本 | 狀態 |", "|---|---|---|---|---|---|"]
    for bank_id, bank in cfg.get("voicebanks", {}).items():
        if bank.get("artist") != artist_id:
            continue
        b = bank_view(cfg, state, bank_id)
        name = bank_id.split("/", 1)[1]
        lines.append(f"| [{fmt(b.get('name'))}]({name}/VOICEBANK.md) | `{name}` | {fmt(b.get('language'))} | {fmt(b.get('framework'))} "
                     f"| {fmt(b['version'])} | {fmt(b.get('status_note'))}；{b['availability']} |")
    return "\n".join(lines) + "\n"


def block_contacts(md: Path, cfg: dict, state: dict, ctx: dict) -> str:
    rows = ["| 藝人 | 官方網頁 | 聯絡窗口 |", "|---|---|---|"]
    rows += [f"| {fmt(a.get('display_name'))} | {fmt(a.get('website'))} | {fmt(a.get('contact'))} |"
             for a in cfg["artists"].values()]
    return "\n".join(rows) + "\n"


def any_public(cfg: dict, state: dict) -> bool:
    return any(state.get(b, {}).get("status") == "public" for b in cfg.get("voicebanks", {}))


def block_readme_notice(md: Path, cfg: dict, state: dict, ctx: dict) -> str:
    if any_public(cfg, state):
        return ("> [!NOTE]\n"
                "> **已開放下載的聲庫，請見下方〈聲庫一覽〉。**\n"
                f"> 聲庫包放在 [GitHub Releases](https://github.com/{gh_repo(cfg)}/releases)，不在倉庫內。\n"
                "> 個人非商業使用免費，不需申請。\n"
                "> **按下下載，即表示你已閱讀並同意 [LICENSE](LICENSE)、[聲庫使用規約](TERMS_OF_USE.md)和個別規約。**\n"
                "> 安裝方式見 [聲庫安裝教學](docs/install-guide.md)。\n")
    return ("> [!NOTE]\n"
            "> **聲庫包目前尚未提供下載。**\n"
            "> 開放下載的時間另行公告。開放後，個人非商業使用免費，不需申請。\n"
            "> 安裝方式已先整理在 [聲庫安裝教學](docs/install-guide.md)。\n")


def block_install_notice(md: Path, cfg: dict, state: dict, ctx: dict) -> str:
    return INSTALL_TEXT[guide_lang(md)]["open" if any_public(cfg, state) else "closed"]


# 技術規格（artist.yaml 的 specs）：聲庫說明頁和網站共用。順序就是顯示順序。
SPEC_LABELS = {
    "encoder": ("編碼器（層 × 寬）", "Encoder (layers × width)", "エンコーダー（層数 × 幅）"),
    "acoustic_backbone": ("Acoustic 主幹（層 × 寬）", "Acoustic backbone (layers × width)", "Acoustic バックボーン（層数 × 幅）"),
    "pitch_backbone": ("Pitch 主幹（層 × 寬）", "Pitch backbone (layers × width)", "Pitch バックボーン（層数 × 幅）"),
    "duration_predictor": ("音長預測", "Duration predictor", "音素長の予測"),
    "phonemes": ("音素數", "Phonemes", "音素数"),
    "merged_phoneme_groups": ("合併的音素", "Merged phonemes", "統合した音素"),
    "vocoder": ("聲碼器", "Vocoder", "ボコーダー"),
    "pitch_shift_range": ("訓練移調範圍", "Pitch shift range in training", "学習時の移調範囲"),
    "acoustic_params": ("Acoustic 參數量", "Acoustic parameters", "Acoustic パラメーター数"),
    "variance_params": ("Variance 參數量", "Variance parameters", "Variance パラメーター数"),
    "training_steps": ("訓練步數（Acoustic / Variance）", "Training steps (acoustic / variance)", "学習ステップ数（Acoustic / Variance）"),
    "audio": ("取樣率 / 梅爾頻帶數", "Sample rate / mel bands", "サンプリング周波数 / メルバンド数"),
}
DURATION_TYPES = {"attn": ("注意力式", "attention", "アテンション"), "fs2": ("卷積式", "convolutional", "畳み込み")}


def spec_rows(bank: dict, lang: str) -> list[list[str]]:
    """技術規格的 [項目, 內容, 鍵值]；沒有填的項目不列出。鍵值供網站查 site/specs.js 的說明。"""
    i, specs, rows = ("zh", "en", "ja").index(lang), bank.get("specs") or {}, []
    for key, labels in SPEC_LABELS.items():
        value = specs.get(key)
        if value is None:
            continue
        text = str(value)
        if key == "duration_predictor" and text in DURATION_TYPES:
            text = (f"{DURATION_TYPES[text][i]} ({text})" if lang == "en" else f"{DURATION_TYPES[text][i]}（{text}）")
        elif key == "merged_phoneme_groups":
            text = ("無", "None", "なし")[i] if value == 0 else (f"{value} 組", f"{value} group{'s' if value != 1 else ''}", f"{value} 組")[i]
        elif key == "pitch_shift_range":
            text += (" 半音", " semitones", " 半音")[i]
        rows.append([labels[i], text, key])
    return rows


def block_specs(md: Path, cfg: dict, state: dict, ctx: dict) -> str:
    rows = spec_rows(ctx["bank"], "zh")
    if not rows:
        return "尚未提供。\n"
    return "\n".join([f"| 項目 | {fmt(ctx['bank']['version'])} |", "|---|---|", *(f"| {label} | {value} |" for label, value, _ in rows)]) + "\n"


def package_specs(source: Path) -> dict:
    """從聲庫包的 dsconfig.yaml 和音素表讀出能確認的規格；讀不到的項目不列出。"""
    with zipfile.ZipFile(source) as z:
        configs = [n for n in z.namelist() if PurePosixPath(n).name == "dsconfig.yaml"]
        if not configs:
            return {}
        path = min(configs, key=lambda n: len(PurePosixPath(n).parts))
        conf, found = yaml.safe_load(z.read(path).decode("utf-8")) or {}, {}
        table = str(PurePosixPath(path).parent / str(conf.get("phonemes")))
        if table.endswith(".json") and table in z.namelist():
            ids = list(json.loads(z.read(table)).values())
            found = {"phonemes": len(ids), "merged_phoneme_groups": sum(ids.count(i) > 1 for i in set(ids))}
    if conf.get("hidden_size"):
        found["encoder"] = conf["hidden_size"]
    if m := re.fullmatch(r"(.+?)_[\d.]+k_.*_([\d.]+)", str(conf.get("vocoder"))):
        found["vocoder"] = f"{m[1]} {m[2]}"
    if shift := ((conf.get("augmentation_args") or {}).get("random_pitch_shifting") or {}).get("range"):
        found["pitch_shift_range"] = f"{shift[0]:+g} ~ {shift[1]:+g}"
    if conf.get("sample_rate") and conf.get("num_mel_bins"):
        found["audio"] = f"{conf['sample_rate'] / 1000:g} kHz / {conf['num_mel_bins']}"
    return found


def spec_errors(bank_id: str, bank: dict, source: Path) -> list[str]:
    """填寫的技術規格和聲庫包的實際內容不一致的項目。"""
    specs, errors = bank.get("specs") or {}, []
    for key, actual in package_specs(source).items():
        written = specs.get(key)
        same = str(written).split("×")[-1].strip() == str(actual) if key == "encoder" else str(written) == str(actual)
        if written is not None and not same:
            what = f"寬度 {actual}" if key == "encoder" else f"「{actual}」"
            errors.append(f"{artist_config(bank_id)}：{bank_id.split('/', 1)[1]}.specs.{key} 寫「{written}」，但聲庫包是{what}")
    return errors


BLOCKS = {
    "specs": block_specs,
    "readme-notice": block_readme_notice,
    "install-notice": block_install_notice,
    "catalog": block_catalog,
    "install-table": block_install_table,
    "artist-banks": block_artist_banks,
    "contacts": block_contacts,
}


# ---------------------------------------------------------------- 個別規約（中、英、日）

BANK_TERMS = {"zh": "TERMS.md", "en": "TERMS.en.md", "ja": "TERMS.ja.md"}  # 範本在 templates/voicebank/bank/
BANK_TERMS_TEXT = {
    "zh": {"unset": UNSET, "scope": "| 用途 | 預設 | 本聲庫（{}） |", "release": "本聲庫 release 日", "dated": "{}（本聲庫 release 日）", "updated": "{}（規約公告日）",
           "notice": "尚未定案。下表的「預設」欄是建議的保守設定；「本聲庫」欄請依委託合約填寫在 "
                     "[`artist.yaml`](../artist.yaml)，再執行 `py scripts/svsrel.py sync`。"},
    "en": {"unset": "(to be determined)", "scope": "| Use | Default | This voicebank ({}) |",
           "release": "release date of this voicebank", "dated": "{} (release date of this voicebank)",
           "updated": "{} (date these terms were announced)",
           "notice": "These terms are not final. Items marked \"(to be determined)\" have not been decided."},
    "ja": {"unset": "（未定）", "scope": "| 用途 | 標準 | 本ライブラリ（{}） |",
           "release": "本ライブラリのリリース日", "dated": "{}（本ライブラリのリリース日）",
           "updated": "{}（規約の公表日）",
           "notice": "本規約はまだ確定していません。「（未定）」の項目は決定していません。"},
}
GENERATED = "<!--generated: 由 scripts/svsrel.py 產生，請修改 artist.yaml 或 templates/voicebank/bank/ 的範本，不要直接修改本檔-->\n"


def english_name(cfg: dict, bank_id: str, value):
    """英文版使用的名稱：聲庫名稱查 name_en，藝人名稱查 artist.name_en；沒有填寫時用原名。"""
    bank = get_bank(cfg, bank_id)
    artist = cfg["artists"][bank["artist"]]
    names = {str(artist["display_name"]).partition("（")[0]: artist.get("name_en")}
    names[bank["name"]] = bank.get("name_en") or names.get(bank["name"])
    english = names.get(value)
    return value if english in (None, "無") else str(english)


def bank_terms(cfg: dict, state: dict, bank_id: str, lang: str) -> tuple[str, list[str]]:
    """由範本和設定檔產生一種語言的個別規約。回傳內容，以及缺少的翻譯。"""
    bank, artist = bank_view(cfg, state, bank_id), dict(cfg["artists"][get_bank(cfg, bank_id)["artist"]])
    words, table, untranslated = BANK_TERMS_TEXT[lang], cfg.get("translations") or {}, []
    artist_name = str(artist["display_name"]).partition("（")[0]

    def phrase(value) -> str:
        """固定用語：查 voicebanks.yaml 的 translations。"""
        if value is None:
            return words["unset"]
        value = fmt(value)
        if lang == "zh":
            return value
        translated = (table.get(value) or {}).get(lang)
        if not translated:
            untranslated.append(f"voicebanks.yaml：translations 的「{value}」（{lang}）")
        return translated or value

    def free_text(key: str) -> str:
        """自由填寫的文字：優先用 <欄位>_en、<欄位>_ja。"""
        value = bank.get(key)
        if lang == "zh" or value is None or fmt(value) in table:
            return phrase(value)
        translated = bank.get(f"{key}_{lang}")
        if not translated:
            untranslated.append(f"{artist_config(bank_id)}：{bank_id.split('/', 1)[1]}.{key}_{lang}")
        return translated or fmt(value)

    def contact() -> str:
        value = artist.get("contact")
        address, bracket, role = fmt(value).partition("（")
        if lang == "zh" or value is None or not bracket:
            return phrase(value) if value in (None, "無") else fmt(value)
        role = phrase(role.rstrip("）"))
        return f"{address} ({role})" if lang == "en" else f"{address}（{role}）"

    def effective() -> str:
        value = bank["terms_effective_date"]
        if "規約公告日" in value:
            return words["updated"].format(value.partition("（")[0])
        if "本聲庫 release 日" not in value:
            return value
        date = value.partition("（")[0]
        return words["release"] if date == value else words["dated"].format(date)

    def scope() -> str:
        chosen = bank.get("scope") or {}
        rows = [f"| {phrase(i['label'])} | {phrase(i['default'])} | {phrase(chosen.get(i['key']))} |"
                for i in cfg["scope_template"]]
        return "\n".join([words["scope"].format(bank["version"]), "|---|---|---|", *rows])

    special = {
        "bank.id": lambda: bank_id.replace("/", " / "),
        "bank.terms_effective_date": effective,
        "bank.hand_drawn_fanart": lambda: phrase(bank.get("hand_drawn_fanart")),
        "artist.name": lambda: (english_name(cfg, bank_id, artist_name) if lang == "en" else artist_name),
        "auto.original-name": lambda: f"; original name: {original['name']}" if bank["name"] != original["name"] else "",
        "artist.contact": contact,
        "artist.website": lambda: phrase(artist.get("website")) if artist.get("website") in (None, "無") else artist["website"],
        "auto.scope": scope,
        "auto.terms-notice": lambda: f"> [!WARNING]\n> {words['notice']}" if missing_params(cfg, bank_id) else "",
        **{f"bank.{key}": (lambda key=key: free_text(key)) for key in ("credit_note", "revenue_share", "extra_restrictions")},
    }
    original = dict(bank)  # 權利標示的固定格式一律用原名
    if lang == "en":
        for key in ("name", "rights_holder", "image_owner"):
            bank[key] = english_name(cfg, bank_id, bank.get(key))
    ctx = {"terms": terms_view(cfg), "artist": artist, "bank": bank, "original": original}

    def value_of(m: re.Match) -> str:
        path = m.group(1)
        if path in special:
            return special[path]()
        try:
            value = resolve(path, ctx)
        except KeyError:
            die(f"{artist_config(bank_id)} 缺少個別規約需要的欄位 {path}")
        return words["unset"] if value is None else fmt(value)

    template = (TEMPLATE / "bank" / BANK_TERMS[lang]).read_text(encoding="utf-8")
    lines = []
    for line in template.splitlines():
        if cond := re.match(r"〔([?!])bank\.(\w+)〕", line):  # 〔?欄位〕= true 時才保留；〔!欄位〕= 不是 true 時才保留
            if (bank.get(cond[2]) is True) != (cond[1] == "?"):
                continue
            line = line[cond.end():]
        lines.append(line)
    text = re.sub(r"〔([\w.-]+)〕", value_of, "\n".join(lines) + "\n")
    title, _, rest = re.sub(r"\n{3,}", "\n\n", text).partition("\n")
    return f"{title}\n\n{GENERATED}{rest.lstrip(chr(10))}", untranslated


def missing_translations(cfg: dict, bank_id: str) -> list[str]:
    found = [item for lang in ("en", "ja") for item in bank_terms(cfg, {}, bank_id, lang)[1]]
    vocoder = get_bank(cfg, bank_id).get("vocoder")
    found += [f"voicebanks.yaml：translations 的「{vocoder}」（{lang}）" for lang in ("en", "ja")
              if vocoder and not ((cfg.get("translations") or {}).get(vocoder) or {}).get(lang)]
    return [f"{item} 缺少翻譯" for item in dict.fromkeys(found)]


# ---------------------------------------------------------------- 網頁（site/）

SITE = ROOT / "site"
SITE_DATA = "site/voicebanks.js"      # 網頁讀取的聲庫清單
SITE_IMAGES = "site/voicebanks"       # 已公開聲庫的立繪
SITE_DEMOS = "site/demos"             # 試聽用的 mp3


def portrait_member(source: Path, name: str | None) -> str | None:
    """立繪在聲庫 zip 裡的路徑；找不到時傳回 None。"""
    if not name or not source.exists():
        return None
    with zipfile.ZipFile(source) as z:
        return next((n for n in z.namelist() if PurePosixPath(n).name == name), None)


def image_size(path: Path) -> tuple[int, int]:
    """PNG 的寬高；其他格式傳回 (0, 0)，網頁會完整顯示整張圖。"""
    head = path.read_bytes()[:24]
    return struct.unpack(">II", head[16:24]) if head[:8] == b"\x89PNG\r\n\x1a\n" else (0, 0)


def site_image(bank_id: str, bank: dict, status: str) -> dict | None:
    """從聲庫包取出立繪放進網頁。只處理已公開的聲庫，避免提早公開立繪。"""
    name = bank.get("image_portrait")
    if status != "public" or not name:
        return None
    target = ROOT / SITE_IMAGES / f"{bank_id.replace('/', '-')}{PurePosixPath(name).suffix.lower()}"
    source = bank_dir(bank_id) / bank["release"]["source"]
    if member := portrait_member(source, name):
        with zipfile.ZipFile(source) as z:
            data = z.read(member)
        if not target.exists() or target.read_bytes() != data:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    if not target.exists():               # 這台電腦沒有聲庫包，網頁上也還沒有這張圖
        return None
    width, height = image_size(target)
    return {"src": target.relative_to(SITE).as_posix(), "width": width, "height": height, "owner": fmt(bank.get("image_owner"))}


def note_to_midi(name: str) -> int | None:
    m = re.fullmatch(r"([A-G])(#?)(-?\d+)", name.strip())
    return None if not m else "C D EF G A B".index(m[1]) + bool(m[2]) + (int(m[3]) + 1) * 12


def site_pitch(bank_id: str, version: str) -> list[list[float]]:
    """各音高的錄音秒數，給網頁畫音域圖；沒有統計 CSV 時是空的。"""
    data = stats_dir(bank_id, version) / "data"
    path = next((data / n for n in ("pitch_hist.csv", "pitch_distribution.csv") if (data / n).exists()), None)
    if not path:
        return []
    rows = sorted((int(r["midi"]), round(float(r.get("seconds") or r.get("total_seconds") or 0), 1))
                  for r in dataset_charts.read_rows(path))
    rows = [r for r in rows if r[1] >= 1]  # 不到 1 秒的音高幾乎看不見，不列出
    return [[midi, dict(rows).get(midi, 0)] for midi in range(rows[0][0], rows[-1][0] + 1)] if rows else []


SITE_USAGES = ("non_commercial", "platform_revenue", "commercial_release")  # 網頁上每個聲庫都會標示的用途


def usage_status(value) -> str | None:
    """從 scope 的文字判斷能不能用：yes = 可以，ask = 要先取得授權，no = 不可以，None = 未定或看不出來。"""
    text = "" if value is None else fmt(value).strip()
    if re.match("不允許|不可|不得|禁止", text):
        return "no"
    if re.search("(?<!不)需[^，。；]*(?:同意|授權|申請|洽談)", text):
        return "ask"
    return "yes" if re.match("允許|可以", text) else None


def demo_settings(bank: dict) -> dict | None:
    """試聽設定；ustx 沒填或寫「無」時，這個聲庫不提供試聽。"""
    demo = bank.get("demo") or {}
    return demo if demo.get("ustx") not in (None, "無") else None


DEMO_PITCH = {"聲庫": "bank", "專案": "project"}   # 試聽的音高曲線來源；沒填時用聲庫自己的


def demo_pitch(demo: dict) -> str:
    return DEMO_PITCH.get(demo.get("pitch") or "聲庫", "bank")


def demo_path(bank_id: str) -> Path:
    return ROOT / SITE_DEMOS / f"{bank_id.replace('/', '-')}.mp3"


def site_demo(bank_id: str, bank: dict, status: str) -> dict | None:
    """網頁上的試聽。只提供已公開的聲庫，避免提早公開還沒發佈的聲音。"""
    demo, path = demo_settings(bank), demo_path(bank_id)
    if status != "public" or not demo or not path.exists():
        return None

    def texts(key: str) -> dict:
        return {lang: demo.get(key + ext) or demo.get(key) for lang, ext in (("zh", ""), ("en", "_en"), ("ja", "_ja"))}
    # 網址帶上內容代碼，換了試聽之後瀏覽器才不會播放舊的快取
    return {"src": f"{path.relative_to(SITE).as_posix()}?v={render_demo.read_mark(path) or sha256(path)[:16]}",
            "title": texts("title"), "credit": texts("credit")}


def demo_errors(bank_id: str, bank: dict) -> list[str]:
    """試聽的設定和工具有沒有問題；沒有設定試聽時不檢查。"""
    demo = demo_settings(bank)
    if not demo:
        return []
    where = f"{artist_config(bank_id)}：{bank_id.split('/', 1)[1]}.demo"
    errors = [f"{where}.{key} 還沒填，試聽會顯示這一項" for key in ("title", "credit") if demo.get(key) in (None, "無")]
    start, end = demo.get("start"), demo.get("end")
    if any(v is not None and (isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0) for v in (start, end)):
        errors.append(f"{where} 的 start 和 end 要填秒數，例如 42.5")
    elif start is not None and end is not None and end <= start:
        errors.append(f"{where}.end 要大於 start")
    if demo.get("pitch") not in (None, *DEMO_PITCH):
        errors.append(f"{where}.pitch 要填「聲庫」或「專案」")
    ustx = bank_dir(bank_id) / demo["ustx"]
    if not ustx.resolve().is_relative_to(bank_dir(bank_id).resolve()):
        errors.append(f"{where}.ustx 要放在 voicebanks/{bank_id}/ 底下，填相對路徑")
    elif not ustx.exists() and not demo_path(bank_id).exists():
        errors.append(f"找不到試聽專案 {ustx.relative_to(ROOT).as_posix()}")
    elif not errors and demo_outdated(bank_id, bank):
        errors += [f"渲染試聽需要 {tool}" for tool in render_demo.missing_tools()]
    return errors


def demo_outdated(bank_id: str, bank: dict) -> bool:
    """專案、範圍或聲庫改過，需要重新渲染。這台電腦沒有專案檔時，沿用現有的 mp3。"""
    demo = demo_settings(bank)
    ustx, package = bank_dir(bank_id) / demo["ustx"], bank_dir(bank_id) / bank["release"]["source"]
    if not ustx.exists() or not package.exists():
        return False
    return render_demo.read_mark(demo_path(bank_id)) != render_demo.fingerprint(
        ustx, package, demo.get("start"), demo.get("end"), demo_pitch(demo))


def ensure_demo(bank_id: str, bank: dict, force: bool = False) -> None:
    """需要時重新渲染試聽；沒有改變就沿用現有的 mp3。"""
    demo, path = demo_settings(bank), demo_path(bank_id)
    if not demo:
        return
    if not force and not demo_outdated(bank_id, bank):
        print(f"試聽沒有改變：{path.relative_to(ROOT).as_posix()}")
        return
    print("渲染試聽中，通常需要 1 到數分鐘……")
    try:
        length = render_demo.render(bank_dir(bank_id) / demo["ustx"], bank_dir(bank_id) / bank["release"]["source"],
                                    demo.get("start"), demo.get("end"), path, fmt(demo["title"]),
                                    demo_pitch(demo))
    except render_demo.RenderError as e:
        die(f"試聽渲染失敗，還沒有上傳或公開任何東西。\n{e}\n修正後再執行一次；"
            f"這次不提供試聽的話，把 {artist_config(bank_id)} 的 demo.ustx 改成「無」。")
    print(f"試聽：{path.relative_to(ROOT).as_posix()}（{length:.0f} 秒，{path.stat().st_size / 1000:.0f} KB）")


def sync_site(cfg: dict, state: dict) -> list[str]:
    """更新網頁的聲庫清單和立繪，傳回有變更的檔案。"""
    if not (SITE / "index.html").exists():
        return []
    items, changed = [], []
    for bank_id in cfg["voicebanks"]:
        bank, artist = bank_view(cfg, state, bank_id), cfg["artists"][get_bank(cfg, bank_id)["artist"]]
        st = state.get(bank_id, {})
        status, version = st.get("status", "unreleased"), bank["version"]
        limits = bank.get("extra_restrictions")
        ends = [note_to_midi(n) for n in re.split("[～~]", str(bank.get("range") or ""))]
        public = {k: (None if artist.get(k) in (None, "無") else fmt(artist[k])) for k in ("contact", "website")}
        before = {p: p.read_bytes() for p in (ROOT / SITE_IMAGES).glob("*")}
        image = site_image(bank_id, bank, status)
        changed += [p.relative_to(ROOT).as_posix() for p in (ROOT / SITE_IMAGES).glob("*") if before.get(p) != p.read_bytes()]
        artist_name = str(artist["display_name"]).partition("（")[0]
        if image:
            image["owner_en"] = english_name(cfg, bank_id, image["owner"])
        items.append({
            "id": bank_id, "name": bank["name"], "name_en": english_name(cfg, bank_id, bank["name"]),
            "artist": artist_name, "artist_en": english_name(cfg, bank_id, artist_name),
            "status": status, "version": version, "framework": bank["framework"],
            "language": dict(zip(("zh", "en", "ja"), LANGUAGE_NAMES.get(bank["language"], (bank["language"],) * 3))),
            "singer": bank.get("singer"), "phonemizer": bank.get("phonemizer"), "range": bank.get("range"),
            "range_midi": ends if len(ends) == 2 and None not in ends else None,
            "release_date": bank["release_date"] if status == "public" else None,  # 公開後才顯示
            "release_url": release_url(cfg, st["tag"]) if status == "public" else None,  # 規約在 Release 頁面，不直接連到 zip
            "page": blob_url(cfg, f"voicebanks/{bank_id}/VOICEBANK.md"),
            "terms": {lang: blob_url(cfg, f"voicebanks/{bank_id}/{name}") for lang, name in BANK_TERMS.items()},
            "restrictions": None if limits in (None, "無") else {
                "zh": limits, "en": bank.get("extra_restrictions_en") or limits, "ja": bank.get("extra_restrictions_ja") or limits},
            "specs": {lang: spec_rows(bank, lang) for lang in ("zh", "en", "ja")} if spec_rows(bank, "zh") else None,
            "usage": {key: usage_status((bank.get("scope") or {}).get(key)) for key in SITE_USAGES},
            "credit": {"text": bank.get("credit"), "note": None if bank.get("credit_note") in (None, "無") else {
                lang: bank.get("credit_note" + ext) or bank["credit_note"] for lang, ext in (("zh", ""), ("en", "_en"), ("ja", "_ja"))}},
            "contact": (public["contact"] or "").partition("（")[0] or None, "website": public["website"],
            "demo": site_demo(bank_id, bank, status), "image": image, "pitch": site_pitch(bank_id, version),
        })
    items.sort(key=lambda b: b["status"] != "public")  # 可以下載的排在前面
    text = ("// 由 scripts/svsrel.py 自動產生，請不要手動修改。\nwindow.VOICEBANKS = "
            + re.sub(r"\[\s+(-?[\d.]+),\s+(-?[\d.]+)\s+\]", r"[\1, \2]", json.dumps(items, ensure_ascii=False, indent=2)) + ";\n")
    path = ROOT / SITE_DATA
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8", newline="\n")
        changed.append(SITE_DATA)
    return changed


# ---------------------------------------------------------------- sync

def markdown_files() -> list[Path]:
    files = []
    for p in ROOT.rglob("*.md"):
        if SKIP_DIRS.intersection(p.relative_to(ROOT).parts) or p.name in BANK_TERMS.values():  # 個別規約整份重新產生
            continue
        files.append(p)
    return sorted(files)


def render(md: Path, text: str, cfg: dict, state: dict) -> str:
    ctx = context_for(md, cfg, state)

    def inline(m: re.Match) -> str:
        try:
            value = fmt(resolve(m.group(1), ctx))
        except KeyError:
            die(f"{md.relative_to(ROOT)}：找不到參數 {m.group(1)}")
        return f"<!--v:{m.group(1)}-->{value}<!--/v-->"

    def block(m: re.Match) -> str:
        name = m.group(2)
        if name not in BLOCKS:
            die(f"{md.relative_to(ROOT)}：未知的區塊 {name}")
        return m.group(1) + BLOCKS[name](md, cfg, state, ctx) + m.group(4)

    text = INLINE_RE.sub(inline, text)
    return BLOCK_RE.sub(block, text)


def refresh_state(cfg: dict, state: dict) -> bool:
    """草稿在 GitHub 上被發佈後，把狀態改成 public。"""
    changed = False
    for bank_id, st in state.items():
        if st.get("status") != "draft":
            continue
        r = run("gh", "release", "view", st["tag"], "-R", gh_repo(cfg), "--json", "isDraft,publishedAt",
                "--jq", '"\\(.isDraft) \\(.publishedAt)"', check=False)
        if r.returncode == 0 and r.stdout.strip().startswith("false"):
            published = r.stdout.split()[1]
            st["status"] = "public"
            # 使用 GitHub 上實際的公開時間，換算成本機時區的日期
            st["published_at"] = dt.datetime.fromisoformat(published.replace("Z", "+00:00")).astimezone().date().isoformat()
            print(f"{bank_id}：GitHub 上的 Release 已於 {st['published_at']} 公開，狀態改為 public")
            changed = True
    if changed:
        save_state(state)
    return changed


def cmd_sync(args=None, refresh: bool = True) -> None:
    cfg, state = load()
    if refresh:
        refresh_state(cfg, state)
    changed = []
    for md in markdown_files():
        old = md.read_text(encoding="utf-8")
        new = render(md, old, cfg, state)
        if new != old:
            md.write_text(new, encoding="utf-8", newline="\n")
            changed.append(md.relative_to(ROOT).as_posix())
    for bank_id in cfg["voicebanks"]:
        for lang, name in BANK_TERMS.items():
            path, new = bank_dir(bank_id) / name, bank_terms(cfg, state, bank_id, lang)[0]
            if not path.exists() or path.read_text(encoding="utf-8") != new:
                path.write_text(new, encoding="utf-8", newline="\n")
                changed.append(path.relative_to(ROOT).as_posix())
    changed += sync_site(cfg, state)
    print("已更新：" + ("、".join(changed) if changed else "（沒有變更）"))


# ---------------------------------------------------------------- check

def missing_params(cfg: dict, bank_id: str) -> list[str]:
    """這個聲庫和所屬藝人還沒填的參數。"""
    missing = []
    bank = get_bank(cfg, bank_id)
    where = f"{artist_config(bank_id)}：{bank_id.split('/', 1)[1]}"
    for k, v in cfg["artists"].get(bank["artist"], {}).items():
        if v is None and k != "name_en":
            missing.append(f"{artist_config(bank_id)}：artist.{k}")
    scope = bank.get("scope") or {}
    missing += [f"{where}.scope.{i['key']}" for i in cfg["scope_template"] if scope.get(i["key"]) is None]
    missing += [f"{where}.{k}" for k, v in bank.items()
                if k != "scope" and v is None and not k.endswith(("_en", "_ja"))]
    return missing


def find_missing(cfg: dict, bank_id: str) -> list[str]:
    missing = [f"voicebanks.yaml：terms.{k}" for k, v in cfg["terms"].items() if v is None]
    if not cfg["terms"].get("legal_reviewed"):
        missing.append("voicebanks.yaml：terms.legal_reviewed（規約尚未經法務審閱）")
    missing += missing_params(cfg, bank_id)
    missing += missing_translations(cfg, bank_id)
    scope = get_bank(cfg, bank_id).get("scope") or {}
    missing += [f"{artist_config(bank_id)}：{bank_id.split('/', 1)[1]}.scope.{k} 的「{fmt(scope[k])}」看不出能不能用，"
                "請以「允許」「需事先書面同意」或「不允許」開頭，網頁才能正確標示"
                for k in SITE_USAGES if scope.get(k) is not None and usage_status(scope[k]) is None]
    bdir = bank_dir(bank_id)
    for path in (ROOT / "TERMS_OF_USE.md", bdir / "VOICEBANK.md", bdir / "CHANGELOG.md"):
        text = path.read_text(encoding="utf-8")
        for n, line in enumerate(text.splitlines(), 1):
            if "〈請填寫〉" in line:
                missing.append(f"{path.relative_to(ROOT).as_posix()}:{n} 仍有〈請填寫〉")
    return missing


def release_status(cfg: dict, tag: str) -> str | None:
    """GitHub 上 Release 的狀態：None（不存在）、draft、public。"""
    r = run("gh", "release", "view", tag, "-R", gh_repo(cfg), "--json", "isDraft", "--jq", ".isDraft", check=False)
    if r.returncode == 0:
        return "public" if r.stdout.strip() == "false" else "draft"
    if "not found" in r.stderr.lower():
        return None
    die(f"無法查詢 GitHub Release：{r.stderr.strip()}")


def changed_files() -> list[str]:
    out = run("git", "status", "--porcelain", "--no-renames", "-uall", "-z").stdout
    return [entry[3:] for entry in out.split("\0") if entry]


def is_managed(path: str, bank_id: str) -> bool:
    """publish 可以一併 commit 的檔案：設定、狀態、文件，以及這個聲庫的資料夾。"""
    return (path in ("voicebanks.yaml", "release-state.yaml", *LICENSE_FILES.values()) or path.endswith(".md")
            or re.fullmatch(r"voicebanks/[^/]+/artist\.yaml", path) is not None
            or path == SITE_DATA or path == demo_path(bank_id).relative_to(ROOT).as_posix()
            or path.startswith((f"{SITE_IMAGES}/", f"voicebanks/{bank_id}/")))


def terms_errors(cfg: dict) -> list[str]:
    """共通條款的譯文是不是目前的規約版本。"""
    version = cfg["terms"]["version"]
    return [f"{name} 不是規約 {version} 的譯文，請更新譯文和開頭的 translated-from 版本"
            for name in TERMS_TRANSLATIONS.values()
            if not (ROOT / name).exists()
            or f"<!--translated-from:{version}-->" not in (ROOT / name).read_text(encoding="utf-8")]


def check_git(cfg: dict, bank_id: str) -> list[str]:
    errors = []
    branch = cfg["repo"]["branch"]
    current = run("git", "branch", "--show-current").stdout.strip()
    if current != branch:
        errors.append(f"目前在分支 {current or '（無）'}，請切換到 {branch}")
    run("git", "fetch", "origin", branch)
    behind = run("git", "rev-list", "--count", f"HEAD..origin/{branch}").stdout.strip()
    if behind != "0":
        errors.append(f"本地落後遠端 {behind} 個 commit，請先執行 git pull --ff-only")
    other = [f for f in changed_files() if not is_managed(f, bank_id)]
    if other:
        errors.append("有和發佈無關的未 commit 變更，請先處理：" + "、".join(other))
    return errors


def check_files(cfg: dict, bank_id: str) -> list[str]:
    errors = []
    bank = get_bank(cfg, bank_id)
    version = bank["release"]["version"]
    bdir = bank_dir(bank_id)
    source = bdir / bank["release"]["source"]
    if not source.exists():
        errors.append(f"找不到交付原檔 {source.relative_to(ROOT).as_posix()}")
    elif source.stat().st_size >= 2 * 1024 ** 3:
        errors.append("交付原檔超過 GitHub Release 單檔上限 2 GiB")
    elif (bdir / version / "checksums.sha256").exists():
        errors += checksum_errors(bdir / version)
    if source.exists():
        errors += spec_errors(bank_id, bank, source)
    errors += demo_errors(bank_id, bank)
    changelog = bdir / "CHANGELOG.md"
    text = changelog.read_text(encoding="utf-8") if changelog.exists() else ""
    if not re.search(rf"^## {re.escape(version)}(?![\w.])", text, re.M):
        errors.append(f"CHANGELOG.md 沒有 {version} 的段落（## {version}）")
    errors += terms_errors(cfg)
    license_version = re.search(r"^版本：(\S+)", (ROOT / "LICENSE").read_text(encoding="utf-8"), re.M)
    for lang, prefix in (("en", "Translated from: LICENSE, version "), ("ja", "翻訳元：LICENSE、バージョン ")):
        path = ROOT / LICENSE_FILES[lang]
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        if not license_version or f"{prefix}{license_version[1]}\n" not in text:
            errors.append(f"{path.name} 不是目前 LICENSE 的譯文，請更新譯文和開頭的版本")
    return errors


def find_warnings(cfg: dict, bank_id: str) -> list[str]:
    warnings = []
    version = get_bank(cfg, bank_id)["release"]["version"]
    if not has_stats(bank_id, version):
        warnings.append(f"experiments/{version}/data/ 缺少統計 CSV（{'、'.join(STATS_CSV)}），不會附上統計報告")
    portrait, source = get_bank(cfg, bank_id).get("image_portrait"), bank_dir(bank_id) / get_bank(cfg, bank_id)["release"]["source"]
    if portrait and source.exists() and not portrait_member(source, portrait):
        warnings.append(f"聲庫包裡找不到立繪 {portrait}，網頁不會顯示立繪；請確認 image_portrait")
    specs = get_bank(cfg, bank_id).get("specs") or {}
    if empty := [key for key in SPEC_LABELS if specs.get(key) is None]:
        warnings.append(f"技術規格 specs 還沒填：{'、'.join(empty)}，說明頁和網站不會顯示這些項目")
    bank = get_bank(cfg, bank_id)
    if bank.get("name_en") is None or cfg["artists"][bank["artist"]].get("name_en") is None:
        warnings.append(f"{artist_config(bank_id)} 沒有填英文名稱（name_en），英文版會顯示原名")
    demo = demo_settings(bank)
    if demo and not (bank_dir(bank_id) / demo["ustx"]).exists() and demo_path(bank_id).exists():
        warnings.append(f"這台電腦沒有試聽專案 {demo['ustx']}，會沿用現有的試聽，不會用新版聲庫重新渲染")
    note = str(get_bank(cfg, bank_id).get("status_note") or "")
    if "開發中" in note or "尚未" in note:
        warnings.append(f"status_note 仍是「{note}」，公開後文件會照樣顯示")
    if "本文件是**範本**" in (ROOT / "TERMS_OF_USE.md").read_text(encoding="utf-8"):
        warnings.append("TERMS_OF_USE.md 開頭仍標示「本文件是範本」，會一起打包")
    return warnings


def show(title: str, items: list[str]) -> None:
    if items:
        print(f"{title}（{len(items)}）：")
        for item in items:
            print(f"  - {item}")


def preflight(cfg: dict, bank_id: str) -> bool:
    """檢查所有發佈條件，不修改任何檔案。"""
    print("檢查中……")
    show("提醒", find_warnings(cfg, bank_id))
    errors = [f"尚未填寫：{m}" for m in find_missing(cfg, bank_id)]
    errors += check_files(cfg, bank_id) + check_git(cfg, bank_id)
    show("發佈前必須處理", errors)
    return not errors


def cmd_check(args) -> None:
    cfg, _ = load()
    bank_id = pick_bank(cfg, args.bank)
    version = get_bank(cfg, bank_id)["release"]["version"]
    ok = preflight(cfg, bank_id)
    if release_status(cfg, tag_for(bank_id, version)) == "public":
        print(f"{bank_id} {version} 已經公開；要發佈新版本，請先修改 release.version。")
    elif ok:
        print(f"{bank_id} {version} 可以發佈：py scripts/svsrel.py publish {bank_id}")
    if not ok:
        sys.exit(1)


# ---------------------------------------------------------------- release

def absolutize_links(text: str, src: Path, cfg: dict) -> str:
    """把 Markdown 的相對連結換成 GitHub 上的絕對網址，讓聲庫包裡的文件也能點開。"""
    def repl(m: re.Match) -> str:
        target = m.group(1)
        if re.match(r"^(https?:|mailto:|#)", target):
            return m.group(0)
        path, _, anchor = target.partition("#")
        resolved = os.path.normpath(os.path.join(src.parent, path))
        relpath = Path(resolved).relative_to(ROOT).as_posix()
        url = blob_url(cfg, relpath) + (f"#{anchor}" if anchor else "")
        return f"]({url})"
    return re.sub(r"\]\(([^)\s]+)\)", repl, text)


def strip_markers(text: str) -> str:
    text = INLINE_RE.sub(lambda m: m.group(2), text)
    text = re.sub(r"<!--(translated-from|generated):.*?-->\n", "", text)
    return re.sub(r"<!--/?auto:[\w-]+-->\n?", "", text)


def package_effective(cfg: dict, release_date: str) -> str:
    eff = cfg["terms"].get("effective_date")
    return str(eff) if eff and eff != "auto" else release_date


def install_guide(cfg: dict, state: dict, bank_id: str, entry: dict, lang: str) -> str:
    """附在發行包裡的安裝教學：只列這個聲庫，並視為已公開。"""
    path = ROOT / "docs" / INSTALL_GUIDES[lang]
    only = {**cfg, "voicebanks": {bank_id: get_bank(cfg, bank_id)}}
    text = render(path, path.read_text(encoding="utf-8"), only, {**state, bank_id: {**entry, "status": "public"}})
    return strip_markers(absolutize_links(text, path, cfg))


STATS_CSV = ("segments.csv", "pitch_distribution.csv", "phoneme_distribution.csv")
STATS_CHARTS = {"pitch_distribution": "音高分佈", "pitch_high_range": "高音區音符數",
                "phoneme_distribution": "音素分佈", "segment_length": "段落長度"}


def stats_dir(bank_id: str, version: str) -> Path:
    return bank_dir(bank_id) / "experiments" / version


def ensure_charts(bank_id: str, version: str) -> None:
    """由統計 CSV 產生 SVG 圖表；已經有 PNG 圖表的版本不重複產生。"""
    exp = stats_dir(bank_id, version)
    if (exp / "data").is_dir() and not any((exp / f"{key}_{version}.png").exists() for key in STATS_CHARTS):
        dataset_charts.make_charts(exp)


def has_stats(bank_id: str, version: str) -> bool:
    return all((stats_dir(bank_id, version) / "data" / name).exists() for name in STATS_CSV)


def chart_links(cfg: dict, bank_id: str, version: str) -> list[str]:
    """這個版本的分佈圖，以 Markdown 圖片表示。"""
    exp = stats_dir(bank_id, version)
    charts = [(title, exp / f"{key}_{version}.png") for key, title in STATS_CHARTS.items()]
    charts += [(title, exp / name) for name, title in dataset_charts.CHART_FILES.items()]
    return [f"![{title}]({blob_url(cfg, path.relative_to(ROOT).as_posix())}?raw=true)"
            for title, path in charts if path.exists()]


def stats_report(cfg: dict, bank_id: str, version: str) -> str:
    """用 experiments/<版本>/data 的 CSV 產生給使用者看的統計報告（STATS.md）。"""
    exp = stats_dir(bank_id, version)

    def rows(name: str) -> list[dict]:
        with (exp / "data" / name).open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))

    def url(path: Path) -> str:
        return blob_url(cfg, path.relative_to(ROOT).as_posix())

    segments, pitches, phonemes = (rows(name) for name in STATS_CSV)
    pitches = sorted(((int(r["midi"]), r["note"], int(r["total_notes"]), float(r["total_seconds"]))
                      for r in pitches if int(r["total_notes"])), key=lambda r: r[0])
    # 有 pitch_hist.csv 時，秒數改用母音中音高穩定的時間，和音域分佈圖相同
    voiced = (exp / "data" / "pitch_hist.csv").exists()
    if voiced:
        notes = {r[0]: r[2] for r in pitches}
        pitches = sorted(((int(r["midi"]), r["note"], notes.get(int(r["midi"]), 0), float(r["seconds"]))
                          for r in rows("pitch_hist.csv") if float(r["seconds"]) >= .1), key=lambda r: r[0])
    sung = sum(r[3] for r in pitches)

    def percentile(q: float) -> str:
        acc = 0.0
        for _, note, _, seconds in pitches:
            acc += seconds
            if acc >= sung * q:
                return note
        return pitches[-1][1]

    lengths = [float(r["seconds"]) for r in segments]
    counts = {r["phoneme"]: int(r["total_count"]) for r in phonemes}
    rare = [f"`{p}`" for p, n in counts.items() if n < 5]
    bank = get_bank(cfg, bank_id)
    # 主要音域採用設定檔的建議音域，並算出涵蓋的比例；沒有設定時取 99% 的範圍
    midi = {note: m for m, note, _, _ in pitches}
    low, _, high_note = str(bank.get("range") or "").partition("～")
    if low in midi and high_note in midi:
        covered = sum(r[3] for r in pitches if midi[low] <= r[0] <= midi[high_note]) / sung
        main_range = f"{low}～{high_note}（涵蓋 {covered:.0%} 的演唱時間）"
    else:
        main_range = f"{percentile(0.005)}～{percentile(0.995)}（涵蓋 99% 的演唱時間）"
    silence = [p for p in counts if p in ("SP", "AP")]
    lines = [
        f"# 統計報告：{bank['display_name']} {version}", "",
        "這份報告說明聲庫使用了多少錄音、涵蓋哪些音高和發音，可以用來判斷哪些音域比較穩定。", "",
        "## 總覽", "", "| 項目 | 數值 |", "|---|---|",
        f"| 錄音句數 | {len(segments):,} 句 |",
        f"| 總時長 | {sum(lengths) / 3600:.2f} 小時 |",
        f"| 平均每句 | {sum(lengths) / len(lengths):.1f} 秒 |",
        f"| 音符數 | {sum(r[2] for r in pitches):,} 個 |",
        f"| 主要音域 | {main_range} |",
        f"| 錄音中出現的音素 | {len(counts) - len(silence)} 種（不含靜音和換氣） |", "",
        "## 音高分佈", "",
        *(["演唱時間只計入母音中音高穩定的部分，所以比實際演唱時間短，適合比較各音高的多寡；算法和下方的音域分佈圖相同。", ""] if voiced else []),
        "| 音域 | 音符數 | 演唱時間 | 佔比 |", "|---|---|---|---|",
    ]
    for octave in sorted({r[0] // 12 for r in pitches}):
        part = [r for r in pitches if r[0] // 12 == octave]
        seconds = sum(r[3] for r in part)
        name = octave - 1
        lines.append(f"| C{name}～B{name} | {sum(r[2] for r in part):,} | {seconds:,.0f} 秒 | {seconds / sung:.1%} |")
    high = [r for r in pitches if r[0] >= 72]
    if high:
        lines += ["", "**高音區（C5 以上）**：資料越少的音高，唱起來越可能不穩定。", "",
                  "| 音高 | 音符數 | 演唱時間 |", "|---|---|---|"]
        lines += [f"| {note} | {n:,} | {seconds:.1f} 秒 |" for _, note, n, seconds in high]
    lines += ["", "## 發音", ""]
    lines.append(f"出現少於 5 次、可能比較不穩定的音素：{'、'.join(rare)}。" if rare else "所有音素都至少出現 5 次。")
    for name, key, label in (("kana_stats.csv", "kana", "假名"), ("syllable_stats.csv", "pinyin", "音節")):
        if (exp / "data" / name).exists():
            none = [r[key] for r in rows(name) if r["group"] != "表外" and not int(r["count"])]
            lines += ["", f"錄音中沒有出現的{label}：{'、'.join(none)}。" if none else f"所有常用{label}都有出現。"]
    if charts := chart_links(cfg, bank_id, version):
        lines += ["", "## 圖表", ""]
        if (exp / "data" / "phoneme_stats.csv").exists():
            lines += ["音素分佈圖列出字典裡的所有音素，包括錄音中沒有出現的。", ""]
        for chart in charts:
            lines += [chart, ""]
    lines += ["", "## 原始資料", ""]
    lines += [f"- [{name}]({url(exp / 'data' / name)})" for name in (*STATS_CSV, *(["pitch_hist.csv"] if voiced else []))]
    if (exp / "EXPERIMENT.md").exists():
        lines.append(f"- [完整實驗紀錄]({url(exp / 'EXPERIMENT.md')})")
    lines += ["", "音高是由程式從錄音推算的，可能有少量誤判。", ""]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines))


def stamp_terms(text: str, cfg: dict, bank: dict, version: str, release_date: str, lang: str = "zh",
                updated: bool = False) -> str:
    """在規約標題下方押上版本與日期。updated=True 表示聲庫公開後才更新的規約。"""
    title, _, rest = text.partition("\n")
    terms, effective = cfg["terms"]["version"], package_effective(cfg, release_date)
    stamp = {
        "zh": f"本規約適用於「{bank['name']}」{version}，取代聲庫包內附的舊版規約。規約版本：{terms}；生效日：{effective}。",
        "en": f"These terms apply to \"{bank['name']}\" {version} and replace the earlier terms included in the voicebank "
              f"package. Terms version: {terms}; effective date: {effective}.",
        "ja": f"本規約は「{bank['name']}」{version} に適用され、ライブラリに同梱の旧版の規約に代わるものです。"
              f"規約バージョン：{terms}、発効日：{effective}。",
    }[lang] if updated else {
        "zh": f"本規約隨「{bank['name']}」{version} 發佈。規約版本：{terms}；發佈日期：{release_date}；生效日：{effective}。",
        "en": f"Released with \"{bank['name']}\" {version}. Terms version: {terms}; release date: {release_date}; "
              f"effective date: {effective}.",
        "ja": f"本規約は「{bank['name']}」{version} とともに公開されました。規約バージョン：{terms}、公開日：{release_date}、"
              f"発効日：{effective}。",
    }[lang]
    stamp = f"\n> {stamp}\n"
    return title + "\n" + stamp + rest


def terms_files(cfg: dict, state: dict, bank_id: str, entry: dict, effective: str,
                updated: bool = False) -> tuple[dict, dict]:
    """產生對外提供的共通條款和個別規約（中英日），生效日直接寫成具體日期。回傳兩組 {檔名: 內容}。"""
    bank, state = get_bank(cfg, bank_id), {**state, bank_id: entry}
    cfg = {**cfg, "terms": {**cfg["terms"], "effective_date": effective}}

    def packaged(path: Path, lang: str, text: str | None = None) -> str:
        text = text or render(path, path.read_text(encoding="utf-8"), cfg, state)
        named = {**bank, "name": english_name(cfg, bank_id, bank["name"])} if lang == "en" else bank
        return stamp_terms(strip_markers(absolutize_links(text, path, cfg)), cfg, named, entry["version"],
                           entry["released_at"], lang, updated)

    common = {name: packaged(ROOT / name, lang) for lang, name in {"zh": "TERMS_OF_USE.md", **TERMS_TRANSLATIONS}.items()}
    specific = {name: packaged(bank_dir(bank_id) / name, lang, bank_terms(cfg, state, bank_id, lang)[0])
                for lang, name in BANK_TERMS.items()}
    return common, specific


def bank_terms_asset(bank_id: str, name: str) -> str:
    """個別規約在 Release 的檔名，例如 TERMS_topa_ja-normal.en.md。"""
    return name.replace("TERMS", f"TERMS_{bank_id.replace('/', '_')}", 1)


def readme_txt(cfg: dict, bank_id: str, bank: dict, version: str, release_date: str) -> str:
    artist = cfg["artists"][bank["artist"]]
    return "\n".join([
        f"{bank['display_name']}　{version}",
        f"發佈日期：{release_date}",
        f"聲庫名稱：{bank['name']}　歌手名稱：{bank['singer']}",
        f"聲音提供：{artist['display_name']}　製作：{cfg['repo']['producer']}",
        "",
        "【安裝】",
        "1. 安裝最新版 OpenUtau：https://github.com/openutau/OpenUtau/releases",
        "2. 把本 zip 檔拖進 OpenUtau 視窗。",
        f"3. 歌手選擇 {bank['singer']}，音素器選擇 {bank['phonemizer']}。",
        "完整步驟與疑難排解：見本資料夾內的 INSTALL.md",
        f"線上最新版：{blob_url(cfg, 'docs/install-guide.md')}",
        "",
        "【使用前請閱讀】",
        "本資料夾內的 LICENSE.txt、TERMS_OF_USE.md（共通條款）、TERMS.md（本聲庫的個別規約）。",
        "English: INSTALL.en.md, LICENSE.en.txt, TERMS_OF_USE.en.md, TERMS.en.md",
        "日本語：INSTALL.ja.md、LICENSE.ja.txt、TERMS_OF_USE.ja.md、TERMS.ja.md",
        "個人非商業使用免費，不需申請；下載、安裝或使用本聲庫，即表示已閱讀並同意上述文件。",
        ("影片或直播的平台收益（廣告分潤、贊助）也不需申請；其他商業用途" if platform_revenue_allowed(bank) else "商業用途")
        + "，以及法人或團體的使用，請依規約事先取得同意。",
        f"規約版本：{cfg['terms']['version']}　生效日：{package_effective(cfg, release_date)}",
        f"來源標示：{bank['credit']}",
        f"本聲庫合成的歌聲不是藝人（{artist['display_name']}）本人演唱，發表作品時請清楚標示。",
        "",
        "【第三方元件】",
        "dsvocoder/ 等第三方元件依各自的原授權提供，請保留其中的授權聲明檔案。",
        f"詳見：{blob_url(cfg, 'THIRD_PARTY_LICENSES.md')}",
        "",
        "【聯絡】",
        f"商業授權與所有聯絡事項，請洽{cfg['repo']['contact']}：{fmt(artist.get('contact'))}",
        f"官方網頁：{fmt(artist.get('website'))}",
        "",
    ])


LANGUAGE_NAMES = {"ja": ("日文", "Japanese", "日本語"), "zh": ("中文", "Chinese", "中国語"), "en": ("英文", "English", "英語")}


def platform_revenue_allowed(bank: dict) -> bool:
    return usage_status((bank.get("scope") or {}).get("platform_revenue")) == "yes"


def download_button(url: str, size: int) -> str:
    """Release 頁面最上方的下載按鈕（Shields.io 徽章），直接連到聲庫 zip。"""
    label = quote("下載聲庫 / Download / ダウンロード", safe="")
    message = quote(f"ZIP {size / 1e6:.0f} MB", safe="")
    return (f"[![下載聲庫 / Download voicebank / ライブラリをダウンロード]"
            f"(https://img.shields.io/badge/{label}-{message}-2ea44f?style=for-the-badge)]({url})")


def release_notes(cfg: dict, bank_id: str, bank: dict, version: str, asset: str,
                  terms_asset: str, digest: str, release_date: str, stats: bool,
                  size: int) -> str:
    """GitHub Release 頁面的說明：中文、英文、日文三種語言。"""
    terms = blob_url(cfg, "TERMS_OF_USE.md")
    license_ = {lang: blob_url(cfg, file) for lang, file in LICENSE_FILES.items()}
    specific = {lang: blob_url(cfg, f"voicebanks/{bank_id}/{file}") for lang, file in BANK_TERMS.items()}
    guide = {lang: blob_url(cfg, f"docs/{file}") for lang, file in INSTALL_GUIDES.items()}
    third = blob_url(cfg, "THIRD_PARTY_LICENSES.md")
    openutau = "https://github.com/openutau/OpenUtau/releases"
    name, singer, phonemizer = bank["name"], bank["singer"], bank["phonemizer"]
    zh, en, ja = LANGUAGE_NAMES.get(bank["language"], (bank["language"],) * 3)
    limits = bank.get("extra_restrictions")
    extra = {"zh": [], "en": [], "ja": []}
    revenue = platform_revenue_allowed(bank)
    free = {"zh": "影片或直播的平台收益（廣告分潤、贊助）也不需申請。" if revenue else "",
            "en": " Ad revenue and viewer support on video and streaming platforms are also allowed without applying." if revenue else "",
            "ja": "動画・配信プラットフォームでの収益（広告収入、投げ銭など）も申請不要です。" if revenue else ""}
    other = {"zh": "其他商業用途" if revenue else "商業用途", "en": "Other commercial use" if revenue else "Commercial use",
             "ja": "その他の商用利用" if revenue else "商用利用"}
    if limits and limits != "無":
        extra = {"zh": [f"- **本聲庫另外規定**：{limits}"],
                 "en": ["- **Additional rule for this voicebank**: " + bank.get("extra_restrictions_en", "see the voicebank-specific terms.")],
                 "ja": ["- **このライブラリの追加規定**：" + bank.get("extra_restrictions_ja", "個別規約をご確認ください。")]}
    charts = []
    if stats:
        charts = ["## 數據分佈 / Data distribution / データ分布", "",
                  "錄音資料越多的音高和發音，通常唱得越穩定。<br>",
                  "Pitches and sounds with more recorded data are usually more stable.<br>",
                  "収録データが多い音高や発音ほど、安定して歌える傾向があります。", ""]
        for chart in chart_links(cfg, bank_id, version):
            charts += [chart, ""]
    artist = cfg["artists"][bank["artist"]]
    contact = fmt(artist.get("contact")).split("（")[0]  # 括號裡的身分只用於中文文件
    links = [f"- 聯絡窗口 / Contact / お問い合わせ：{contact}"]
    if artist.get("website") not in (None, "無"):
        links.append(f"- 官方網頁 / Official website / 公式サイト：{artist['website']}")
    terms_version, effective = cfg["terms"]["version"], package_effective(cfg, release_date)
    return "\n".join([
        f"# {bank['display_name']} {version}",
        "",
        download_button(download_url(cfg, tag_for(bank_id, version), asset), size),
        "",
        "> [!IMPORTANT]",
        # 規約連結直接放在各語言的句子裡，讀者只會看到自己語言的版本
        f"> **按下下載，即表示你已閱讀並同意 [LICENSE]({license_['zh']})、[聲庫使用規約]({terms})和[個別規約]({specific['zh']})；"
        "不同意請勿下載。**",
        ">",
        f"> **By downloading, you confirm that you have read and agree to the [LICENSE]({license_['en']}), the "
        f"[Terms of Use]({blob_url(cfg, TERMS_TRANSLATIONS['en'])}) and the [voicebank-specific terms]({specific['en']}). "
        "If you do not agree, do not download.**",
        ">",
        f"> **ダウンロードした時点で、[LICENSE]({license_['ja']})、[利用規約]({blob_url(cfg, TERMS_TRANSLATIONS['ja'])})、"
        f"[個別規約]({specific['ja']})を読み、同意したものとみなします。同意しない場合はダウンロードしないでください。**",
        "",
        "## 中文",
        "",
        f"「{name}」是由真實藝人授權製作的{zh}歌聲合成聲庫。輸入旋律和歌詞，它就會唱出來。"
        "**個人非商業使用免費，不需申請**。" + free["zh"],
        "",
        "### 安裝",
        "",
        f"1. 安裝最新版 [OpenUtau]({openutau})。",
        f"2. 下載 `{asset}`，不用解壓縮，直接拖進 OpenUtau 視窗。",
        f"3. 歌手選擇 `{singer}`，音素器選擇 **{phonemizer}**。",
        "",
        f"詳細步驟見 `INSTALL.md` 或[線上安裝教學]({guide['zh']})。",
        "",
        "### 使用規則",
        "",
        "- 發表作品時請標示來源，並說明這是合成的歌聲，不是藝人本人演唱。",
        "- 請勿轉傳或販售聲庫檔案、冒充藝人本人，或用於 AI 訓練。",
        "- 請勿用於政治、宗教、成人、仇恨或其他可能損害藝人名譽的內容。",
        f"- {other['zh']}，以及法人或團體的使用，請依規約事先取得同意。",
        *extra["zh"],
        "",
        "## English",
        "",
        f"\"{english_name(cfg, bank_id, name)}\" is a {en} singing voicebank made with the authorization of the real artist behind the voice. "
        "Enter a melody and lyrics, and it sings them. "
        "**Free for personal, non-commercial use. No application needed.**" + free["en"],
        "",
        "### Installation",
        "",
        f"1. Install the latest version of [OpenUtau]({openutau}).",
        f"2. Download `{asset}` and drag it into the OpenUtau window without unzipping it.",
        f"3. Select `{singer}` as the singer and **{phonemizer}** as the phonemizer.",
        "",
        f"For detailed steps, see `INSTALL.en.md` or the [online installation guide]({guide['en']}).",
        "",
        "### Rules",
        "",
        "- Credit the voicebank, and make clear that the vocals are synthesized and not sung by the artist.",
        "- Do not redistribute or sell the voicebank files, impersonate the artist, or use them for AI training.",
        "- Do not use it for political, religious, adult or hateful content, or anything that may harm the artist's "
        "reputation.",
        f"- {other['en']}, and use by companies or organizations, requires prior permission as set out in the terms.",
        *extra["en"],
        "",
        "## 日本語",
        "",
        f"「{name}」は、実在のアーティストの許諾を得て制作された{ja}の歌声合成ライブラリです。"
        "メロディーと歌詞を入力すると歌います。**個人の非商用利用は無料で、申請は不要です**。" + free["ja"],
        "",
        "### インストール",
        "",
        f"1. 最新版の [OpenUtau]({openutau}) をインストールします。",
        f"2. `{asset}` をダウンロードし、解凍せずに OpenUtau のウィンドウへドラッグします。",
        f"3. シンガーに `{singer}`、音素器（Phonemizer）に **{phonemizer}** を選択します。",
        "",
        f"詳しい手順は `INSTALL.ja.md` または[オンラインのインストール方法]({guide['ja']})をご覧ください。",
        "",
        "### 利用ルール",
        "",
        "- 作品を公開する際はクレジットを表記し、合成音声であり、アーティスト本人の歌唱ではないことを明示してください。",
        "- ライブラリの再配布や販売、本人へのなりすまし、AI 学習への利用は禁止です。",
        "- 政治、宗教、成人向け、ヘイトに関する内容や、アーティストの名誉を損なうおそれのある内容には使用できません。",
        f"- {other['ja']}、および法人・団体による利用は、規約に従って事前に許可を得てください。",
        *extra["ja"],
        "",
        *charts,
        "---",
        "",
        "**來源標示 / Credit / クレジット表記**",
        "",
        f"> {bank['credit']}",
        "",
        "| 檔案 / File / ファイル | 說明 / Description / 説明 |",
        "|---|---|",
        f"| `{asset}` | 聲庫 / Voicebank / 歌声ライブラリ |",
        "| `INSTALL.md`<br>`INSTALL.en.md`<br>`INSTALL.ja.md` | 安裝教學 / Installation guide / インストール方法<br>"
        "（中文 / English / 日本語） |",
        *(["| `STATS.md` | 統計報告 / Statistics report / 統計レポート |"] if stats else []),
        "| `TERMS_OF_USE.md`<br>`TERMS_OF_USE.en.md`<br>`TERMS_OF_USE.ja.md` | 聲庫使用規約 / Terms of Use / 利用規約<br>"
        "（中文 / English / 日本語） |",
        f"| `{terms_asset}`<br>`{terms_asset[:-3]}.en.md`<br>`{terms_asset[:-3]}.ja.md` | "
        "個別規約 / Voicebank-specific terms / 個別規約<br>（中文 / English / 日本語） |",
        "| `SHA256SUMS` | 雜湊值 / Checksums / ハッシュ値 |",
        "",
        *links,
        f"- 發佈日期 / Released / 公開日：{release_date}",
        f"- 規約版本 / Terms version / 規約バージョン：{terms_version}（{effective}）",
        f"- 第三方元件 / Third-party components / 第三者コンポーネント：[THIRD_PARTY_LICENSES]({third})",
        f"- SHA-256：`{digest}`",
        "",
        "以上為簡化說明，各語言版本與規約有出入時，以中文版規約為準。<br>",
        "This page is a summary. If it differs from the terms, the Chinese version of the terms prevails.<br>",
        "このページは要約です。規約と相違がある場合は、中国語版の規約が優先します。",
        "",
    ])


def checksum_errors(version_dir: Path) -> list[str]:
    errors = []
    for line in (version_dir / "checksums.sha256").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        path = version_dir / name.lstrip("*")
        where = path.relative_to(ROOT).as_posix()
        if not path.exists():
            errors.append(f"找不到 {where}")
        elif sha256(path) != digest:
            errors.append(f"{where} 的雜湊值和 checksums.sha256 不符")
    return errors


def ensure_checksums(version_dir: Path, source: Path) -> None:
    """新版本第一次發佈時，自動產生交付原檔的雜湊檔。"""
    sums = version_dir / "checksums.sha256"
    if not sums.exists():
        name = os.path.relpath(source, version_dir).replace("\\", "/")
        sums.write_text(f"{sha256(source)} *./{name}\n", encoding="utf-8", newline="\n")
        print(f"已產生 {sums.relative_to(ROOT).as_posix()}")


def singer_website(zin: zipfile.ZipFile, root_dir: str, website: str | None) -> dict[str, bytes]:
    """把 OpenUtau「造訪歌手網站」的網址改成藝人的官方網頁，回傳要取代的檔案。

    網址在 character.txt 的 web= 那一行；character.yaml 如果也有 web，OpenUtau 會優先採用，所以一起改。
    website 裡沒有網址（例如未定）時不修改；寫「無」時移除網址，OpenUtau 就不會顯示這個按鈕。
    """
    link = re.search(r"https?://[^\s（）]+", str(website))
    if not link and website != "無":
        return {}
    url = link[0] if link else ""
    txt, yml = f"{root_dir}/character.txt", f"{root_dir}/character.yaml"
    names, found = zin.namelist(), {}
    config = (yaml.safe_load(zin.read(yml).decode("utf-8-sig")) or {}) if yml in names else {}
    if txt in names:
        # 和 OpenUtau 相同：character.yaml 沒有指定編碼時，character.txt 是 shift_jis
        encoding = config.get("text_file_encoding") or "shift_jis"
        text = zin.read(txt).decode(encoding)
        eol = "\r\n" if "\r\n" in text else "\n"
        lines = [line for line in text.splitlines() if not re.match(r"\s*web\s*[=:：]", line, re.I)]
        found[txt] = (eol.join([*lines, *([f"web={url}"] if url else [])]) + eol).encode(encoding)
    if config.get("web"):
        text = re.sub(r"(?m)^web:.*\n?", "", zin.read(yml).decode("utf-8-sig")).rstrip("\r\n")
        found[yml] = (text + "\n" + (f"web: {json.dumps(url)}\n" if url else "")).encode("utf-8")
    return found


def build_package(cfg: dict, state: dict, bank_id: str) -> dict:
    """產生發行包、規約和 Release 說明，不修改狀態檔。"""
    bank = get_bank(cfg, bank_id)
    rcfg = bank["release"]
    version, asset, root_dir = rcfg["version"], rcfg["asset"], rcfg["package_root"]
    bdir = bank_dir(bank_id)
    version_dir = bdir / version
    source = bdir / rcfg["source"]
    tag = tag_for(bank_id, version)
    ensure_checksums(version_dir, source)

    # 所有日期一律採用 release 日期（今天）。
    release_date = dt.date.today().isoformat()
    entry = {"version": version, "tag": tag, "asset": asset, "status": "draft",
             "url": download_url(cfg, tag, asset), "released_at": release_date}

    dist = version_dir / "dist"
    dist.mkdir(parents=True, exist_ok=True)
    terms_common, terms_bank = terms_files(cfg, state, bank_id, entry, package_effective(cfg, release_date))
    guides = {name: install_guide(cfg, state, bank_id, entry, lang) for lang, name in INSTALL_ASSETS.items()}
    ensure_charts(bank_id, version)
    stats = stats_report(cfg, bank_id, version) if has_stats(bank_id, version) else None
    extras = {
        **{f"{root_dir}/{'LICENSE.txt' if name == 'LICENSE' else name}": (ROOT / name).read_text(encoding="utf-8")
           for name in LICENSE_FILES.values()},
        **{f"{root_dir}/{name}": content for name, content in terms_common.items()},
        **{f"{root_dir}/{name}": content for name, content in terms_bank.items()},
        **{f"{root_dir}/{name}": content for name, content in guides.items()},
        f"{root_dir}/readme.txt": readme_txt(cfg, bank_id, bank, version, release_date),
    }
    if stats:
        extras[f"{root_dir}/STATS.md"] = stats
    out = dist / asset
    with zipfile.ZipFile(source) as zin:
        clash = set(zin.namelist()).intersection(extras)
        if clash:
            die(f"交付原檔已經有這些檔案：{', '.join(sorted(clash))}")
        replaced = singer_website(zin, root_dir, cfg["artists"][bank_id.split("/")[0]].get("website"))
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
            for info in zin.infolist():
                data = replaced.get(info.filename) or zin.read(info.filename)
                zout.writestr(info, data, compress_type=info.compress_type)
            for name, content in extras.items():
                zout.writestr(name, content.replace("\n", "\r\n") if name.endswith(".txt") else content)
    digest = sha256(out)
    entry["sha256"] = digest
    terms_asset = bank_terms_asset(bank_id, "TERMS.md")
    bank_assets = {bank_terms_asset(bank_id, name): content for name, content in terms_bank.items()}
    notes = dist / "RELEASE_NOTES.md"
    for path, content in (
        *((dist / name, content) for name, content in terms_common.items()),
        *((dist / name, content) for name, content in bank_assets.items()),
        *((dist / name, content) for name, content in guides.items()),
        *([(dist / "STATS.md", stats)] if stats else []),
        (dist / "SHA256SUMS", f"{digest} *{asset}\n"),
        (notes, release_notes(cfg, bank_id, bank, version, asset, terms_asset, digest, release_date,
                              stats=bool(stats), size=out.stat().st_size)),
    ):
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"發行包：{out.relative_to(ROOT).as_posix()}（{out.stat().st_size / 1e6:.1f} MB）")
    print(f"SHA-256：{digest}")
    return {"entry": entry, "tag": tag, "title": f"{bank['display_name']} {version}", "notes": notes,
            "files": [out, *(dist / name for name in terms_common),
                      *(dist / name for name in bank_assets), *(dist / name for name in guides),
                      *([dist / "STATS.md"] if stats else []), dist / "SHA256SUMS"]}


def upload_draft(cfg: dict, pkg: dict, exists: bool) -> None:
    tag, repo = pkg["tag"], ("-R", gh_repo(cfg))
    files = [str(f) for f in pkg["files"]]
    text = ("--title", pkg["title"], "--notes-file", str(pkg["notes"]))
    print(f"{'更新' if exists else '建立'} Release 草稿 {tag}，上傳中……")
    if exists:
        run("gh", "release", "upload", tag, *files, "--clobber", *repo, capture=False)
        run("gh", "release", "edit", tag, *text, "--draft", *repo)
    else:
        run("gh", "release", "create", tag, *files, "--draft", *text,
            "--target", cfg["repo"]["branch"], *repo, capture=False)


def record_state(state: dict, bank_id: str, entry: dict) -> None:
    """寫入發佈狀態和發行包雜湊值，並同步所有文件。"""
    save_state({**state, bank_id: entry})
    (bank_dir(bank_id) / entry["version"] / "dist.sha256").write_text(
        f"{entry['sha256']} *./dist/{entry['asset']}\n", encoding="utf-8", newline="\n")
    cmd_sync(refresh=False)


def cmd_release(args) -> None:
    cfg, state = load()
    bank_id = pick_bank(cfg, args.bank)
    errors = check_files(cfg, bank_id)
    missing = find_missing(cfg, bank_id)
    show("提醒", find_warnings(cfg, bank_id))
    show("尚未填寫", missing)
    show("必須處理", errors)
    if errors:
        sys.exit(1)
    if missing and not args.allow_incomplete:
        die("請先填寫上列設定，或加上 --allow-incomplete（文件會顯示〈未定〉）")
    if args.dry_run:
        build_package(cfg, state, bank_id)
        print("--dry-run：沒有上傳，也沒有修改發佈狀態。")
        return
    tag = tag_for(bank_id, get_bank(cfg, bank_id)["release"]["version"])
    status = release_status(cfg, tag)
    if status == "public":
        die(f"Release {tag} 已經公開，不會修改已公開的版本。請改版本號後再發佈。")
    ensure_demo(bank_id, get_bank(cfg, bank_id))
    pkg = build_package(cfg, state, bank_id)
    upload_draft(cfg, pkg, exists=status == "draft")
    record_state(state, bank_id, pkg["entry"])
    print(f"\n草稿已建立，只有你看得到：https://github.com/{gh_repo(cfg)}/releases")
    print(f"確認後執行 py scripts/svsrel.py publish {bank_id} 公開。")


def cmd_demo(args) -> None:
    """只渲染試聽，先在自己的電腦聽聽看。"""
    cfg, state = load()
    bank_id = pick_bank(cfg, args.bank)
    bank = get_bank(cfg, bank_id)
    if not demo_settings(bank):
        die(f"還沒有設定試聽，請先填寫 {artist_config(bank_id)} 的 demo")
    if not (bank_dir(bank_id) / demo_settings(bank)["ustx"]).exists():
        die(f"找不到試聽專案 voicebanks/{bank_id}/{demo_settings(bank)['ustx']}")
    if not (bank_dir(bank_id) / bank["release"]["source"]).exists():
        die(f"找不到交付原檔 voicebanks/{bank_id}/{bank['release']['source']}")
    errors = demo_errors(bank_id, bank)
    show("必須處理", errors)
    if errors:
        sys.exit(1)
    ensure_demo(bank_id, bank, force=args.force)
    cmd_sync(refresh=False)
    print(f"聽聽看：start {demo_path(bank_id).relative_to(ROOT)}")
    print(f"沒問題後執行 py scripts/svsrel.py publish {bank_id}，試聽會一起推送到網頁。")


# ---------------------------------------------------------------- publish

def commit_and_push(cfg: dict, bank_id: str, message: str) -> str:
    """commit 並推送發佈相關的檔案，回傳 commit SHA。"""
    files = [f for f in changed_files() if is_managed(f, bank_id)]
    if files:
        run("git", "add", "-A", "--", *files)
        run("git", "commit", "-m", message)
    run("git", "push", "origin", f"HEAD:{cfg['repo']['branch']}")
    return run("git", "rev-parse", "HEAD").stdout.strip()


def confirm(cfg: dict, bank_id: str, headline: str, assume_yes: bool) -> None:
    print(f"\n{headline}")
    branch = cfg["repo"]["branch"]
    show("會一併 commit 的現有變更", changed_files())
    show("會一併推送的現有 commit",
         run("git", "log", "--format=%h %s", f"origin/{branch}..HEAD").stdout.splitlines())
    if assume_yes:
        return
    try:
        answer = input("確定執行？[y/N] ")
    except EOFError:
        answer = ""
    if answer.strip().lower() not in ("y", "yes"):
        print("已取消，沒有修改任何東西。")
        sys.exit(1)


def cmd_publish(args) -> None:
    cfg, state = load()
    bank_id = pick_bank(cfg, args.bank)
    bank = get_bank(cfg, bank_id)
    version = bank["release"]["version"]
    tag = tag_for(bank_id, version)
    url = release_url(cfg, tag)
    status = release_status(cfg, tag)

    if status == "public":
        entry = state.get(bank_id, {})
        if entry.get("tag") != tag:
            die(f"Release {tag} 已經公開，但 release-state.yaml 沒有紀錄。請改版本號後再發佈。")
        errors = check_git(cfg, bank_id) + demo_errors(bank_id, bank)
        show("必須處理", errors)
        if errors:
            sys.exit(1)
        confirm(cfg, bank_id, f"{tag} 已經公開，不會再改發行包；只會更新文件和試聽並推送。", args.yes)
        refresh_state(cfg, state)
        ensure_demo(bank_id, bank)
        cmd_sync(refresh=False)
        commit_and_push(cfg, bank_id, f"Sync docs for {bank_id} {version}")
        print(f"文件已是最新：{url}")
        return

    if not preflight(cfg, bank_id):
        print("\n尚未開始發佈，沒有修改任何東西。處理後再執行一次即可。")
        sys.exit(1)
    if run("git", "ls-remote", "--tags", "origin", f"refs/tags/{tag}").stdout.strip():
        die(f"遠端已經有 tag {tag}，公開時會指向舊的 commit。請先確認這個 tag 的來源。")
    confirm(cfg, bank_id, f"即將公開發佈「{bank['display_name']}」{version} 到 {gh_repo(cfg)}（tag：{tag}）。"
            "公開後任何人都能下載。", args.yes)

    print("\n[1/4] 打包")
    ensure_demo(bank_id, bank)
    pkg = build_package(cfg, state, bank_id)
    print("\n[2/4] 上傳草稿")
    upload_draft(cfg, pkg, exists=status == "draft")
    print("\n[3/4] 更新文件並推送")
    record_state(state, bank_id, {**pkg["entry"], "status": "public",
                                  "published_at": pkg["entry"]["released_at"]})
    sha = commit_and_push(cfg, bank_id, f"Release {bank_id} {version}")
    print("\n[4/4] 公開 Release")
    # tag 指向剛推送的 commit，tag 裡的文件就是發佈當時的版本
    r = run("gh", "release", "edit", tag, "--draft=false", "--target", sha, "-R", gh_repo(cfg), check=False)
    if r.returncode != 0 or release_status(cfg, tag) != "public":
        die(f"Release 還沒公開，但文件已經推送。請立刻重新執行 publish。{r.stderr.strip()}")
    print(f"\n發佈完成：{url}")


# ---------------------------------------------------------------- update-terms

TERMS_LINE_RE = re.compile(r"^- 規約版本 / Terms version / 規約バージョン：.*$", re.M)
TERMS_NOTICE_RE = re.compile(r"<!--terms-update-->.*?<!--/terms-update-->\n+", re.S)


def updated_notes(body: str, version: str, effective: str) -> str:
    """在現有的 Release 說明換上新的規約版本，並加上規約更新的提示；其他內容不變。"""
    body = body.replace("\r\n", "\n")
    line = f"- 規約版本 / Terms version / 規約バージョン：{version}（{effective}）"
    body, count = TERMS_LINE_RE.subn(lambda _: line, body)
    if count != 1:
        die("Release 說明裡找不到「規約版本」這一行，請先在 GitHub 頁面確認內容")
    notice = "\n".join([
        "<!--terms-update-->",
        "> [!NOTE]",
        f"> **規約已更新為 {version}（{effective} 起適用）。** 聲庫 zip 裡附的是舊版規約，請以本頁附件和倉庫的最新版本為準。",
        ">",
        f"> **The terms have been updated to {version} (effective {effective}).** The voicebank zip contains the earlier terms. "
        "The files on this page and the latest version in the repository apply.",
        ">",
        f"> **規約を {version} に更新しました（{effective} から適用）。** ライブラリの zip には旧版の規約が入っています。"
        "本ページの添付ファイルとリポジトリの最新版が適用されます。",
        "<!--/terms-update-->",
        "", ""])
    body = TERMS_NOTICE_RE.sub("", body)
    head, mark, rest = body.partition("\n## 中文\n")
    if not mark:
        die("Release 說明裡找不到「## 中文」段落，請先在 GitHub 頁面確認內容")
    return head.rstrip("\n") + "\n\n" + notice + mark.lstrip("\n") + rest


def cmd_update_terms(args) -> None:
    """規約改版後，更新已公開 Release 的規約附件和說明。聲庫 zip 和雜湊值不變。"""
    cfg, state = load()
    if args.bank:
        get_bank(cfg, args.bank)
    banks = [args.bank] if args.bank else [b for b in cfg["voicebanks"] if state.get(b, {}).get("status") == "public"]
    errors = terms_errors(cfg)
    for bank_id in banks:
        if state.get(bank_id, {}).get("status") != "public":
            errors.append(f"{bank_id} 還沒有公開的 Release；發佈時會直接使用新版規約")
        errors += [f"尚未填寫：{m}" for m in find_missing(cfg, bank_id)]
    # 頁面上的規約連結指向 GitHub，所以倉庫必須先更新
    branch = cfg["repo"]["branch"]
    run("git", "fetch", "origin", branch)
    if changed_files():
        errors.append("有未 commit 的變更，請先 commit 並推送")
    elif run("git", "rev-parse", "HEAD").stdout != run("git", "rev-parse", f"origin/{branch}").stdout:
        errors.append(f"本地和遠端的 {branch} 不同，請先推送或 git pull --ff-only")
    if not banks:
        errors.append("沒有已公開的聲庫")
    show("必須處理", list(dict.fromkeys(errors)))
    if errors:
        sys.exit(1)

    version, plans = cfg["terms"]["version"], []
    for bank_id in banks:
        entry = state[bank_id]
        r = run("gh", "release", "view", entry["tag"], "-R", gh_repo(cfg), "--json", "isDraft,body,assets")
        live = json.loads(r.stdout)
        if live["isDraft"]:
            die(f"Release {entry['tag']} 是草稿，請改用 publish")
        fixed = cfg["terms"].get("effective_date")
        effective = str(fixed) if fixed and fixed != "auto" else max(str(entry["released_at"]), fmt(cfg["terms"].get("updated") or ""))
        digests = {a["name"]: a.get("digest") for a in live["assets"]}
        body = live["body"].replace("\r\n", "\n")

        def outdated(effective: str, updated: bool) -> dict:
            """和 Release 附件內容不同的規約檔案。"""
            common, specific = terms_files(cfg, state, bank_id, entry, effective, updated)
            files = {**common, **{bank_terms_asset(bank_id, name): text for name, text in specific.items()}}
            return {name: text for name, text in files.items()
                    if digests.get(name) != "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()}

        # 發佈之後規約沒有再改過：zip 裡的就是最新版，不用加提示
        if not TERMS_NOTICE_RE.search(body) and not outdated(package_effective(cfg, str(entry["released_at"])), False):
            print(f"{bank_id}：Release 的規約已經是最新的 {version}")
            continue
        files = outdated(effective, True)
        notes = updated_notes(body, version, effective)
        if files or notes.strip() != body.strip():
            plans.append((bank_id, entry["tag"], files, notes))
        else:
            print(f"{bank_id}：Release 的規約已經是最新的 {version}")
    for bank_id, tag, files, _ in plans:
        show(f"{tag}：更新說明，並換掉附件", list(files))
    if not plans:
        return
    if args.dry_run:
        print("--dry-run：沒有修改任何東西。")
        return
    if not args.yes:
        try:
            answer = input(f"這些頁面已經公開。確定把規約更新為 {version}？聲庫 zip 不會改變。[y/N] ")
        except EOFError:
            answer = ""
        if answer.strip().lower() not in ("y", "yes"):
            print("已取消，沒有修改任何東西。")
            sys.exit(1)
    for bank_id, tag, files, notes in plans:
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in {**files, "NOTES.md": notes}.items():
                (Path(tmp) / name).write_text(text, encoding="utf-8", newline="\n")
            if files:
                run("gh", "release", "upload", tag, *(str(Path(tmp) / name) for name in files), "--clobber", "-R", gh_repo(cfg))
            run("gh", "release", "edit", tag, "--notes-file", str(Path(tmp) / "NOTES.md"), "-R", gh_repo(cfg))
        print(f"已更新：{release_url(cfg, tag)}")


# ---------------------------------------------------------------- main

def cmd_new(args) -> None:
    """從範本建立藝人和聲庫的檔案；不覆寫任何已存在的檔案。"""
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*/[a-z0-9][a-z0-9-]*", args.bank):
        die("名稱格式是 <藝人>/<聲庫>，只能用小寫英數與連字號，例如 artist-id/ja-normal")
    if not re.fullmatch(r"v\d[\w.]*", args.version):
        die("版本號格式例如 v1、v1.2")
    artist_id, bank_name_id = args.bank.split("/")
    cfg, _ = load()
    if args.bank in cfg["voicebanks"] or bank_dir(args.bank).exists():
        die(f"{args.bank} 已經存在")
    existing = cfg["artists"].get(artist_id)
    adir = ROOT / "voicebanks" / artist_id
    if not existing and adir.exists():
        die(f"voicebanks/{artist_id} 已經存在，但沒有 artist.yaml")
    artist_name = args.artist_name or (existing["display_name"].split("（")[0] if existing else None)
    if not artist_name:
        die("新藝人請加上 --artist-name <藝人名稱>")
    for value in (artist_name, args.bank_name or ""):
        if re.search(r"[\n\"#:〔〕|<>]", value):
            die(f"名稱不能包含換行、引號或 # : | < > 等符號：{value}")
    tokens = {"藝人ID大寫": artist_id.upper(), "藝人ID": artist_id, "藝人名稱": artist_name, "聲庫ID": bank_name_id,
              "聲庫名稱": args.bank_name or artist_name, "語言代碼": args.lang, "語言": LANGUAGE_NAMES[args.lang][0],
              "音素器": "DIFFS JA" if args.lang == "ja" else "null", "版本": args.version, "年": str(dt.date.today().year)}

    def fill(name: str) -> str:
        text = (TEMPLATE / name).read_text(encoding="utf-8")
        return re.sub(r"〔([^〕]+)〕", lambda m: tokens[m[1]], text)

    def write(path: Path, text: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"  {path.relative_to(ROOT).as_posix()}")

    print("已建立：")
    settings = fill("artist.yaml")
    if existing:
        block = settings.split("\nvoicebanks:\n", 1)[1]
        old = (adir / "artist.yaml").read_text(encoding="utf-8").rstrip("\n")
        write(adir / "artist.yaml", old + "\n\n" + block)
    else:
        write(adir / "artist.yaml", settings)
        write(adir / "ARTIST.md", fill("ARTIST.md"))
    bdir = bank_dir(args.bank)
    for name in ("VOICEBANK.md", "CHANGELOG.md"):  # 個別規約由 sync 產生
        write(bdir / name, fill(f"bank/{name}"))
    write(bdir / "experiments" / args.version / "EXPERIMENT.md", fill("bank/EXPERIMENT.md"))
    (bdir / args.version / "release").mkdir(parents=True)
    (bdir / "experiments" / args.version / "data").mkdir()
    cmd_sync(refresh=False)
    print(f"""
接下來：
  1. 填寫 voicebanks/{artist_id}/artist.yaml 裡的 null，以及各文件的〈請填寫〉
  2. 聲庫包放進 voicebanks/{args.bank}/{args.version}/release/{artist_id}_{args.version}.zip
  3. 統計 CSV 放進 voicebanks/{args.bank}/experiments/{args.version}/data/
  4. 在 THIRD_PARTY_LICENSES.md 第 4 節加上這個聲庫
  5. 檢查：py scripts/svsrel.py check {args.bank}""")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
        sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="聲庫發佈工具")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("sync", help="把 YAML 設定的值同步到 Markdown").set_defaults(func=cmd_sync)
    n = sub.add_parser("new", help="從範本新增藝人或聲庫")
    n.add_argument("bank", help="<藝人>/<聲庫>，小寫英數與連字號，例如 artist-id/ja-normal")
    n.add_argument("--artist-name", help="藝人名稱；藝人已存在時可以省略")
    n.add_argument("--bank-name", help="聲庫（角色）名稱，預設和藝人名稱相同")
    n.add_argument("--lang", choices=sorted(LANGUAGE_NAMES), default="ja", help="語言，預設 ja")
    n.add_argument("--version", default="v1", help="第一個版本號，預設 v1")
    n.set_defaults(func=cmd_new)
    bank_help = "<藝人>/<聲庫>，例如 topa/ja-normal；只有一個聲庫時可以省略"
    c = sub.add_parser("check", help="檢查能不能發佈，列出所有問題")
    c.add_argument("bank", nargs="?", help=bank_help)
    c.set_defaults(func=cmd_check)
    u = sub.add_parser("publish", help="一鍵發佈並公開")
    u.add_argument("bank", nargs="?", help=bank_help)
    u.add_argument("--yes", action="store_true", help="不詢問，直接發佈")
    u.set_defaults(func=cmd_publish)
    d = sub.add_parser("demo", help="用 OpenUtau 渲染試聽，只在自己的電腦")
    d.add_argument("bank", nargs="?", help=bank_help)
    d.add_argument("--force", action="store_true", help="沒有改變也重新渲染")
    d.set_defaults(func=cmd_demo)
    r = sub.add_parser("release", help="只打包並建立 GitHub Release 草稿")
    r.add_argument("bank", nargs="?", help=bank_help)
    r.add_argument("--allow-incomplete", action="store_true", help="還有未定參數時仍繼續")
    r.add_argument("--dry-run", action="store_true", help="只打包，不上傳")
    r.set_defaults(func=cmd_release)
    t = sub.add_parser("update-terms", help="更新已公開 Release 的規約，不動聲庫 zip")
    t.add_argument("bank", nargs="?", help="<藝人>/<聲庫>；省略時更新所有已公開的聲庫")
    t.add_argument("--yes", action="store_true", help="不詢問，直接更新")
    t.add_argument("--dry-run", action="store_true", help="只列出會更新的檔案，不上傳")
    t.set_defaults(func=cmd_update_terms)
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

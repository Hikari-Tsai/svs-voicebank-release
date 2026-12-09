#!/usr/bin/env python3
"""svsrel：聲庫發佈工具。

所有未定參數集中在 voicebanks.yaml；發佈狀態由本工具寫在 release-state.yaml。

用法：
    py scripts/svsrel.py sync                         把 YAML 的值同步到各 Markdown
    py scripts/svsrel.py check   <藝人>/<聲庫>        列出還沒填的參數
    py scripts/svsrel.py release <藝人>/<聲庫>        打包並建立 GitHub Release（固定為草稿）
        --allow-incomplete   還有未定參數時仍繼續（只警告）
        --dry-run            只打包，不上傳、不改發佈狀態

Markdown 中由本工具管理的區塊：
    <!--v:路徑-->值<!--/v-->                 單一值，例如 <!--v:terms.device_limit-->1<!--/v-->
    <!--auto:名稱--> ... <!--/auto:名稱-->     整段產生的表格（catalog、install-table、artist-banks、scope）
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "voicebanks.yaml"
STATE = ROOT / "release-state.yaml"
UNSET = "〈未定〉"
SKIP_DIRS = {".git", "experiments", "license-evidence", "dist"}

INLINE_RE = re.compile(r"<!--v:([\w.]+)-->(.*?)<!--/v-->")
BLOCK_RE = re.compile(r"(<!--auto:([\w-]+)-->\n)(.*?)(<!--/auto:\2-->)", re.S)


# ---------------------------------------------------------------- 讀寫設定

def load() -> tuple[dict, dict]:
    cfg = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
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


def rel(from_file: Path, target: str) -> str:
    """從 from_file 所在資料夾到 repo 內 target 的相對路徑（posix）。"""
    return PurePosixPath(os.path.relpath(ROOT / target, from_file.parent).replace("\\", "/")).as_posix()


def get_bank(cfg: dict, bank_id: str) -> dict:
    bank = cfg.get("voicebanks", {}).get(bank_id)
    if bank is None:
        die(f"voicebanks.yaml 裡沒有聲庫 {bank_id}")
    return bank


# ---------------------------------------------------------------- 計算欄位

def bank_view(cfg: dict, state: dict, bank_id: str) -> dict:
    bank = dict(get_bank(cfg, bank_id))
    rel_cfg = bank.get("release", {})
    st = state.get(bank_id, {})
    status = st.get("status", "unreleased")
    if status == "public":
        bank["download"] = f"[{st['asset']}]({st['url']})"
        bank["availability"] = "可下載"
    elif status == "draft":
        bank["download"] = "尚未提供下載（發佈準備中）"
        bank["availability"] = "**尚未提供下載**（發佈準備中）"
    else:
        bank["download"] = "尚未提供下載"
        bank["availability"] = "**尚未提供下載**"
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
        bank["terms_effective_date"] = f"{released}（本聲庫 release 日）"
    else:
        bank["terms_effective_date"] = "本聲庫 release 日"
    return bank


def terms_view(cfg: dict) -> dict:
    terms = dict(cfg["terms"])
    terms["legal_review_note"] = "" if terms.get("legal_reviewed") else "〈請法務確認〉"
    eff = terms.get("effective_date")
    if eff == "auto":
        terms["effective_date_text"] = "各聲庫的 release 日（見各聲庫個別規約）"
    else:
        terms["effective_date_text"] = fmt(eff)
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
                     f"| [個別規約]({terms}) | {fmt(b.get('status_note'))}；{b['availability']} |")
    return "\n".join(lines) + "\n"


def block_install_table(md: Path, cfg: dict, state: dict, ctx: dict) -> str:
    lines = ["| 聲庫 | 歌手名稱 | 音素器 | 聲碼器 | 建議音域 | 下載 |",
             "|---|---|---|---|---|---|"]
    for bank_id in cfg.get("voicebanks", {}):
        b = bank_view(cfg, state, bank_id)
        vb = rel(md, f"voicebanks/{bank_id}/VOICEBANK.md")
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


def block_scope(md: Path, cfg: dict, state: dict, ctx: dict) -> str:
    bank = ctx["bank"]
    version = bank["version"]
    lines = [f"| 用途 | 預設 | 本聲庫（{version}） |", "|---|---|---|"]
    scope = bank.get("scope") or {}
    for item in cfg["scope_template"]:
        lines.append(f"| {item['label']} | {item['default']} | {fmt(scope.get(item['key']))} |")
    return "\n".join(lines) + "\n"


BLOCKS = {
    "catalog": block_catalog,
    "install-table": block_install_table,
    "artist-banks": block_artist_banks,
    "scope": block_scope,
}


# ---------------------------------------------------------------- sync

def markdown_files() -> list[Path]:
    files = []
    for p in ROOT.rglob("*.md"):
        if SKIP_DIRS.intersection(p.relative_to(ROOT).parts):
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
        r = subprocess.run(["gh", "release", "view", st["tag"], "-R", gh_repo(cfg), "--json", "isDraft,publishedAt",
                            "--jq", '"\\(.isDraft) \\(.publishedAt)"'], capture_output=True, text=True)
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
    print("已更新：" + ("、".join(changed) if changed else "（沒有變更）"))


# ---------------------------------------------------------------- check

def find_missing(cfg: dict, bank_id: str) -> list[str]:
    missing = []
    for k, v in cfg["terms"].items():
        if v is None:
            missing.append(f"terms.{k}")
    if not cfg["terms"].get("legal_reviewed"):
        missing.append("terms.legal_reviewed（規約尚未經法務審閱）")
    bank = get_bank(cfg, bank_id)
    artist = cfg["artists"].get(bank["artist"], {})
    for k, v in artist.items():
        if v is None:
            missing.append(f"artists.{bank['artist']}.{k}")
    for k, v in bank.items():
        if k == "scope":
            for sk, sv in (v or {}).items():
                if sv is None:
                    missing.append(f"voicebanks.{bank_id}.scope.{sk}")
        elif v is None:
            missing.append(f"voicebanks.{bank_id}.{k}")
    for path in (ROOT / "TERMS_OF_USE.md", bank_dir(bank_id) / "TERMS.md"):
        text = path.read_text(encoding="utf-8")
        for n, line in enumerate(text.splitlines(), 1):
            if "〈請填寫〉" in line:
                missing.append(f"{path.relative_to(ROOT).as_posix()}:{n} 仍有〈請填寫〉")
    return missing


def cmd_check(args) -> None:
    cfg, _ = load()
    missing = find_missing(cfg, args.bank)
    if missing:
        print(f"{args.bank} 還有 {len(missing)} 個未定項目：")
        for m in missing:
            print(f"  - {m}")
        sys.exit(1)
    print(f"{args.bank}：所有參數都已填寫。")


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
    return re.sub(r"<!--/?auto:[\w-]+-->\n?", "", text)


def package_effective(cfg: dict, release_date: str) -> str:
    eff = cfg["terms"].get("effective_date")
    return str(eff) if eff and eff != "auto" else release_date


def stamp_terms(text: str, cfg: dict, bank: dict, version: str, release_date: str) -> str:
    """在打包的規約標題下方押上版本與日期（一律採用 release 日期）。"""
    title, _, rest = text.partition("\n")
    stamp = (f"\n> 本規約隨「{bank['name']}」{version} 發佈。"
             f"規約版本：{cfg['terms']['version']}；發佈日期：{release_date}；"
             f"生效日：{package_effective(cfg, release_date)}。\n")
    return title + "\n" + stamp + rest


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
        f"詳細說明：{blob_url(cfg, 'docs/install-guide.md')}",
        "",
        "【使用前請閱讀】",
        "本資料夾內的 LICENSE.txt、TERMS_OF_USE.md（共通條款）、TERMS.md（本聲庫的個別規約）。",
        f"規約版本：{cfg['terms']['version']}　生效日：{package_effective(cfg, release_date)}",
        f"來源標示：{bank['credit']}",
        f"本聲庫合成的歌聲不是藝人（{artist['display_name']}）本人演唱，發表作品時請清楚標示。",
        "",
        "【第三方元件】",
        "dsvocoder/ 等第三方元件依各自的原授權提供，請保留其中的授權聲明檔案。",
        f"詳見：{blob_url(cfg, 'THIRD_PARTY_LICENSES.md')}",
        "",
        "【聯絡】",
        f"使用申請、授權與所有聯絡事項，請洽{cfg['repo']['contact']}。",
        "",
    ])


def release_notes(cfg: dict, bank_id: str, bank: dict, version: str, asset: str,
                  terms_asset: str, digest: str, release_date: str) -> str:
    return "\n".join([
        f"## {bank['display_name']} {version}",
        "",
        f"- 發佈日期：{release_date}",
        f"- 規約版本：{cfg['terms']['version']}（生效日：{package_effective(cfg, release_date)}）",
        f"- 聲庫名稱：{bank['name']}",
        f"- 歌手名稱：`{bank['singer']}`（{bank['framework']}，音素器 {bank['phonemizer']}）",
        f"- 安裝方式：[聲庫安裝教學]({blob_url(cfg, 'docs/install-guide.md')})",
        f"- 使用前請閱讀：[LICENSE]({blob_url(cfg, 'LICENSE')})、"
        f"[聲庫使用規約]({blob_url(cfg, 'TERMS_OF_USE.md')})、"
        f"[個別規約]({blob_url(cfg, f'voicebanks/{bank_id}/TERMS.md')})",
        f"- 來源標示：{bank['credit']}",
        "",
        "> 本聲庫合成的歌聲不是藝人本人演唱，發表作品時請清楚標示。",
        "",
        "### 檔案",
        "",
        "| 檔案 | 說明 |",
        "|---|---|",
        f"| `{asset}` | 聲庫包，內含 LICENSE.txt、規約和 readme.txt |",
        "| `TERMS_OF_USE.md` | 聲庫使用規約（共通條款） |",
        f"| `{terms_asset}` | 本聲庫的個別規約 |",
        "| `SHA256SUMS` | 雜湊值 |",
        "",
        f"聲庫包內的第三方元件依各自的原授權提供，詳見 [第三方元件授權]({blob_url(cfg, 'THIRD_PARTY_LICENSES.md')})。",
        "",
        f"SHA-256：`{digest}`",
        "",
    ])


def verify_checksums(version_dir: Path) -> None:
    sums = version_dir / "checksums.sha256"
    if not sums.exists():
        die(f"找不到 {sums.relative_to(ROOT)}")
    for line in sums.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        path = version_dir / name.lstrip("*")
        if not path.exists():
            die(f"找不到 {path.relative_to(ROOT)}")
        if sha256(path) != digest:
            die(f"{path.relative_to(ROOT)} 的雜湊值和 checksums.sha256 不符")
    print("原檔雜湊值驗證通過")


def cmd_release(args) -> None:
    bank_id = args.bank
    cfg, state = load()
    bank = get_bank(cfg, bank_id)
    rcfg = bank["release"]
    version, asset, root_dir = rcfg["version"], rcfg["asset"], rcfg["package_root"]
    bdir = bank_dir(bank_id)
    version_dir = bdir / version
    source = bdir / rcfg["source"]
    tag = tag_for(bank_id, version)

    if not source.exists():
        die(f"找不到交付原檔 {source.relative_to(ROOT)}")
    verify_checksums(version_dir)

    missing = find_missing(cfg, bank_id)
    if missing:
        print(f"還有 {len(missing)} 個未定項目：")
        for m in missing:
            print(f"  - {m}")
        if not args.allow_incomplete:
            die("請先填寫 voicebanks.yaml，或加上 --allow-incomplete（文件會顯示〈未定〉）")
        print("已加上 --allow-incomplete，繼續發佈。")

    if not args.dry_run:
        r = subprocess.run(["gh", "release", "view", tag, "-R", gh_repo(cfg), "--json", "isDraft", "--jq", ".isDraft"],
                           capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip() == "false":
            die(f"Release {tag} 已經公開，不會修改已公開的版本。請改版本號後再發佈。")
        exists = r.returncode == 0
    cmd_sync(refresh=False)

    # 所有日期一律採用 release 日期（今天）。先用記憶體中的狀態產生規約，上傳成功後才寫入狀態檔。
    release_date = dt.date.today().isoformat()
    new_state = {**state, bank_id: {"version": version, "tag": tag, "asset": asset, "status": "draft",
                                    "url": download_url(cfg, tag, asset), "released_at": release_date}}

    # 打包的規約裡，生效日直接寫成具體日期
    cfg_pkg = {**cfg, "terms": {**cfg["terms"], "effective_date": package_effective(cfg, release_date)}}

    def packaged(path: Path) -> str:
        text = render(path, path.read_text(encoding="utf-8"), cfg_pkg, new_state)
        return stamp_terms(strip_markers(absolutize_links(text, path, cfg)), cfg, bank, version, release_date)

    # 產生發行包
    dist = version_dir / "dist"
    dist.mkdir(parents=True, exist_ok=True)
    terms_common = packaged(ROOT / "TERMS_OF_USE.md")
    terms_bank = packaged(bdir / "TERMS.md")
    extras = {
        f"{root_dir}/LICENSE.txt": (ROOT / "LICENSE").read_text(encoding="utf-8"),
        f"{root_dir}/TERMS_OF_USE.md": terms_common,
        f"{root_dir}/TERMS.md": terms_bank,
        f"{root_dir}/readme.txt": readme_txt(cfg, bank_id, bank, version, release_date),
    }
    out = dist / asset
    with zipfile.ZipFile(source) as zin, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        names = set(zin.namelist())
        clash = names.intersection(extras)
        if clash:
            die(f"交付原檔已經有這些檔案：{', '.join(sorted(clash))}")
        for info in zin.infolist():
            zout.writestr(info, zin.read(info.filename), compress_type=info.compress_type)
        for name, content in extras.items():
            zout.writestr(name, content.replace("\n", "\r\n") if name.endswith(".txt") else content)
    digest = sha256(out)
    terms_asset = f"TERMS_{bank_id.replace('/', '_')}.md"
    (dist / "TERMS_OF_USE.md").write_text(terms_common, encoding="utf-8", newline="\n")
    (dist / terms_asset).write_text(terms_bank, encoding="utf-8", newline="\n")
    (dist / "SHA256SUMS").write_text(f"{digest} *{asset}\n", encoding="utf-8", newline="\n")
    notes = dist / "RELEASE_NOTES.md"
    notes.write_text(release_notes(cfg, bank_id, bank, version, asset, terms_asset, digest, release_date),
                     encoding="utf-8", newline="\n")
    print(f"發行包：{out.relative_to(ROOT)}（{out.stat().st_size / 1e6:.1f} MB）")
    print(f"SHA-256：{digest}")

    if args.dry_run:
        print("--dry-run：沒有上傳，也沒有修改發佈狀態。")
        return

    files = [str(out), str(dist / "TERMS_OF_USE.md"), str(dist / terms_asset), str(dist / "SHA256SUMS")]
    title = f"{bank['display_name']} {version}"
    if exists:
        print(f"Release 草稿 {tag} 已存在，更新檔案與說明……")
        subprocess.run(["gh", "release", "upload", tag, *files, "--clobber", "-R", gh_repo(cfg)], check=True)
        subprocess.run(["gh", "release", "edit", tag, "--title", title, "--notes-file", str(notes),
                        "--draft", "-R", gh_repo(cfg)], check=True)
    else:
        print(f"建立 Release 草稿 {tag}，上傳中……")
        subprocess.run(["gh", "release", "create", tag, *files, "--draft", "--title", title,
                        "--notes-file", str(notes), "--target", cfg["repo"]["branch"], "-R", gh_repo(cfg)],
                       check=True)

    new_state[bank_id]["sha256"] = digest
    save_state(new_state)
    (version_dir / "dist.sha256").write_text(f"{digest} *./dist/{asset}\n", encoding="utf-8", newline="\n")
    cmd_sync(refresh=False)
    print()
    print("完成。Release 目前是草稿，只有你看得到：")
    print(f"  https://github.com/{gh_repo(cfg)}/releases")
    print("下一步：")
    print("  1. commit 並推送這次的文件變更")
    print("  2. 確認無誤後，在 GitHub 上按「Publish release」")
    print("  3. 公開後執行 py scripts/svsrel.py sync，文件會自動換成下載連結")


# ---------------------------------------------------------------- main

def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="聲庫發佈工具")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("sync", help="把 voicebanks.yaml 的值同步到 Markdown").set_defaults(func=cmd_sync)
    c = sub.add_parser("check", help="列出還沒填的參數")
    c.add_argument("bank", help="<藝人>/<聲庫>，例如 topa/ja-normal")
    c.set_defaults(func=cmd_check)
    r = sub.add_parser("release", help="打包並建立 GitHub Release 草稿")
    r.add_argument("bank", help="<藝人>/<聲庫>，例如 topa/ja-normal")
    r.add_argument("--allow-incomplete", action="store_true", help="還有未定參數時仍繼續")
    r.add_argument("--dry-run", action="store_true", help="只打包，不上傳")
    r.set_defaults(func=cmd_release)
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

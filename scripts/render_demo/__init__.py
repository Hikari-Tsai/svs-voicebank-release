"""用已安裝的 OpenUtau 渲染試聽用的 mp3，不開視窗。

需要：OpenUtau（Windows 版）、ffmpeg，以及 Windows 內建的 .NET Framework 編譯器。
OpenUtau 裝在其他位置時，用環境變數 OPENUTAU 指定 OpenUtau.exe 所在的資料夾。
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

SOURCE = Path(__file__).with_name("RenderDemo.cs")
REFERENCES = ("System.Private.CoreLib System.Runtime System.Runtime.Extensions System.Linq System.Collections "
              "System.Collections.Concurrent System.Console System.Threading System.Threading.Thread System.Threading.Tasks "
              "System.ObjectModel System.Text.Encoding System.Text.Encoding.CodePages System.Text.Encoding.Extensions "
              "System.Text.RegularExpressions netstandard mscorlib OpenUtau.Core").split()
MARK = "svsrel-demo:"          # 寫在 mp3 的註解，用來判斷設定、專案或聲庫有沒有改過


class RenderError(Exception):
    pass


def find_openutau() -> Path | None:
    roots = [os.environ.get("OPENUTAU"), Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "OpenUtau",
             Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "OpenUtau"]
    return next((Path(r) for r in roots if r and (Path(r) / "OpenUtau.exe").exists()), None)


def find_compiler() -> Path | None:
    path = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Microsoft.NET" / "Framework64" / "v4.0.30319" / "csc.exe"
    return path if path.exists() else None


def missing_tools() -> list[str]:
    """渲染需要、但這台電腦沒有的程式。"""
    return [name for name, found in (
        ("OpenUtau（裝在其他位置時，請用環境變數 OPENUTAU 指定資料夾）", find_openutau()),
        ("ffmpeg（winget install Gyan.FFmpeg）", shutil.which("ffmpeg")),
        (".NET Framework 4 編譯器 csc.exe", find_compiler())) if not found]


def fingerprint(ustx: Path, package: Path, start, end, pitch: str) -> str:
    """專案、聲庫包、範圍、音高來源或渲染程式改變時，值就會不同。"""
    h = hashlib.sha256(f"{start}|{end}|{pitch}".encode())
    for path in (SOURCE, Path(__file__)):
        h.update(path.read_bytes().replace(b"\r\n", b"\n"))
    for path in (ustx, package):
        with path.open("rb") as f:
            h.update(hashlib.file_digest(f, "sha256").digest())
    return h.hexdigest()[:16]


def read_mark(mp3: Path) -> str | None:
    if not mp3.exists():
        return None
    with mp3.open("rb") as f:
        m = re.search(MARK.encode() + rb"([0-9a-f]{16})", f.read(4096))
    return m[1].decode() if m else None


def compile_hook(openutau: Path, out: Path) -> None:
    refs = ";".join(str(openutau / f"{name}.dll") for name in REFERENCES if (openutau / f"{name}.dll").exists())
    r = subprocess.run([str(find_compiler()), "/nologo", "/utf8output", "/noconfig", "/nostdlib", "/nowarn:1701,1702",
                        "/t:library", f"/out:{out}", f"/r:{refs}", str(SOURCE)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        errors = "\n".join(line for line in r.stdout.splitlines() if "error" in line)
        raise RenderError(f"渲染程式和這個版本的 OpenUtau 不相容，無法編譯：\n{errors}")


def render(ustx: Path, package: Path, start, end, mp3: Path, title: str, pitch: str = "bank") -> float:
    """渲染成 mp3，傳回長度（秒）。package 是聲庫 zip；專案裡的歌手會換成這個聲庫。

    pitch：bank = 用聲庫自己預測的音高曲線，project = 用專案裡的曲線。
    """
    if lack := missing_tools():
        raise RenderError("找不到：" + "、".join(lack))
    openutau = find_openutau()
    mark = fingerprint(ustx, package, start, end, pitch)
    with tempfile.TemporaryDirectory(prefix="svsrel-demo-", ignore_cleanup_errors=True) as tmp:
        tmp = Path(tmp)
        hook, wav, project = tmp / "RenderDemo.dll", tmp / "out.wav", tmp / "demo.ustx"
        compile_hook(openutau, hook)
        shutil.copyfile(ustx, project)               # OpenUtau 可能在專案旁邊寫備份檔，所以用副本
        with zipfile.ZipFile(package) as z:
            z.extractall(tmp / "data" / "Singers")
        env = {**os.environ, "DOTNET_STARTUP_HOOKS": str(hook), "SVSREL_DATA": str(tmp / "data"),
               "SVSREL_USTX": str(project), "SVSREL_OUT": str(wav), "SVSREL_PITCH": pitch,
               "SVSREL_START": "" if start is None else str(start), "SVSREL_END": "" if end is None else str(end)}
        try:
            r = subprocess.run([str(openutau / "OpenUtau.exe")], env=env, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=1500)
        except subprocess.TimeoutExpired:
            raise RenderError("OpenUtau 超過 25 分鐘沒有完成") from None
        span = re.search(r"^RANGE (\S+) (\S+)", r.stdout, re.M)
        if r.returncode != 0 or not span or not wav.exists():
            error = re.search(r"^ERROR (.*)", r.stdout, re.M | re.S)
            raise RenderError(error[1].strip() if error else (r.stdout + r.stderr).strip() or "OpenUtau 沒有回應")
        first, last = float(span[1]), float(span[2])
        begin, length = max(0.0, first - 0.3), last - max(0.0, first - 0.3) + 0.6
        made = tmp / "out.mp3"
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{begin:.3f}", "-t", f"{length:.3f}", "-i", str(wav),
                            "-af", f"afade=t=in:d=0.1,afade=t=out:st={length - 0.5:.3f}:d=0.5,loudnorm=I=-16:TP=-1.5",
                            "-ar", "44100", "-b:a", "128k", "-map_metadata", "-1", "-metadata", f"title={title}",
                            "-metadata", f"comment={MARK}{mark}", str(made)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            raise RenderError(f"ffmpeg 轉檔失敗：{r.stderr.strip()}")
        # 固定位元率 128 kbps，從大小就能知道實際長度；不完整時不要蓋掉原本的試聽
        if (actual := made.stat().st_size / 16000) < length - 1:
            raise RenderError(f"渲染結果不完整：應該有 {length:.0f} 秒，實際只有 {actual:.0f} 秒。請再執行一次")
        mp3.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(made, mp3)
    return length

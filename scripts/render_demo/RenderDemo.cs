// 不開視窗，用已安裝的 OpenUtau 把 ustx 渲染成 wav。由 scripts/render_demo/__init__.py 編譯和執行。
//
// OpenUtau 沒有指令列功能，所以用 .NET 的 DOTNET_STARTUP_HOOKS 在 OpenUtau.exe 開啟視窗之前執行這個程式：
// 載入專案、換成指定的聲庫、轉音素、載入聲庫預測的音高曲線、輸出混音，然後直接結束。只使用 OpenUtau 的公開介面。
// 參數由環境變數 SVSREL_* 傳入；所有資料都放在暫存資料夾，不會動到使用者的 OpenUtau 設定、歌手和快取。
// 用 Windows 內建的 csc.exe 編譯，語法只能用到 C# 5。
using System;
using System.Collections.Concurrent;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using System.Threading;
using System.Threading.Tasks;
using OpenUtau.Classic;
using OpenUtau.Core;
using OpenUtau.Core.Editing;
using OpenUtau.Core.Ustx;

/// 代替視窗程式的主執行緒：OpenUtau 要求修改專案的工作都在同一個執行緒上做。
class MainLoop : SynchronizationContext {
    readonly BlockingCollection<Action> queue = new BlockingCollection<Action>();
    public override void Post(SendOrPostCallback d, object state) { queue.Add(delegate { d(state); }); }
    public void Add(Action action) { queue.Add(action); }
    public void RunUntil(Func<bool> done, int seconds, string what) {
        var end = DateTime.UtcNow.AddSeconds(seconds);
        Action action;
        while (!done()) {
            if (queue.TryTake(out action, 50)) action();
            if (DateTime.UtcNow > end) throw new Failure(what + "超過 " + seconds + " 秒沒有完成");
        }
    }
}

class Failure : Exception { public Failure(string message) : base(message) { } }

class Watcher : ICmdSubscriber {
    public readonly HashSet<UVoicePart> Phonemized = new HashSet<UVoicePart>();
    public readonly List<string> Errors = new List<string>();
    public DateTime LastPhonemized = DateTime.UtcNow;
    public void OnNext(UCommand cmd, bool isUndo) {
        var done = cmd as PhonemizedNotification;
        if (done != null) { Phonemized.Add(done.part); LastPhonemized = DateTime.UtcNow; }
        var error = cmd as ErrorMessageNotification;
        if (error != null) Errors.Add((error.message + " " + error.e).Trim());
    }
}

class StartupHook {
    static string Arg(string name) { return Environment.GetEnvironmentVariable("SVSREL_" + name) ?? ""; }
    static double Seconds(string name, double fallback) {
        return Arg(name) == "" ? fallback : double.Parse(Arg(name), CultureInfo.InvariantCulture);
    }
    static string Text(double value) { return value.ToString("0.###", CultureInfo.InvariantCulture); }

    public static void Initialize() {
        int code = 1;
        Console.OutputEncoding = new UTF8Encoding(false);
        try { Run(); code = 0; }
        catch (Failure e) { Console.WriteLine("ERROR " + e.Message); }
        catch (Exception e) { Console.WriteLine("ERROR " + e); }
        Console.Out.Flush();
        Environment.Exit(code);   // 不讓 OpenUtau 繼續開啟視窗
    }

    const string PITD = OpenUtau.Core.Format.Ustx.PITD;

    /// 和 OpenUtau 選單的「載入算繪音高曲線」相同：由聲庫的音高模型預測每一句怎麼滑音、抖音。
    static void LoadBankPitch(UProject project, List<UVoicePart> parts, MainLoop loop) {
        loop.RunUntil(delegate { return parts.All(p => p.renderPhrases.Count > 0); }, 60, "準備樂句");
        var phrases = parts.Select(p => p.renderPhrases.Count).ToList();
        foreach (var part in parts) {
            var renderer = project.tracks[part.trackNo].RendererSettings.Renderer;
            if (renderer == null || !renderer.SupportsRenderPitch)
                throw new Failure("這個聲庫沒有音高模型，請把 demo.pitch 改成「專案」");
            WaitPhrases(parts, phrases, loop);
            new LoadRenderedPitch().Run(project, part, new List<UNote>(), DocManager.Inst);
            bool posted = false;   // 曲線是排進主執行緒寫入的，等它寫完
            loop.Add(delegate { posted = true; });
            loop.RunUntil(delegate { return posted; }, 60, "寫入音高曲線");
            var curve = part.curves.FirstOrDefault(c => c.abbr == PITD);
            if (curve == null || curve.xs.Count == 0) throw new Failure("聲庫沒有產生音高曲線：" + part.DisplayName);
            Console.WriteLine("PITCH " + part.trackNo + " " + curve.xs.Count + " " + curve.ys.Min() + " " + curve.ys.Max()
                + " " + curve.ys.Count(y => Math.Abs(y) >= 600));
        }
        WaitPhrases(parts, phrases, loop);
    }

    /// 寫入曲線後，OpenUtau 會清空樂句、在背景重新準備；太早輸出會得到空的音檔。等數量恢復並穩定下來。
    static void WaitPhrases(List<UVoicePart> parts, List<int> phrases, MainLoop loop) {
        var since = DateTime.UtcNow;
        loop.RunUntil(delegate {
            if (!parts.Select(p => p.renderPhrases.Count).SequenceEqual(phrases)) since = DateTime.UtcNow;
            return (DateTime.UtcNow - since).TotalSeconds > 1.5;
        }, 120, "重新準備樂句");
    }

    static void Run() {
        Encoding.RegisterProvider(CodePagesEncodingProvider.Instance);
        var paths = PathManager.Inst;
        typeof(PathManager).GetProperty("DataPath").SetValue(paths, Arg("DATA"), null);
        typeof(PathManager).GetProperty("CachePath").SetValue(paths, Path.Combine(Arg("DATA"), "Cache"), null);
        Directory.CreateDirectory(paths.CachePath);

        var loop = new MainLoop();
        SynchronizationContext.SetSynchronizationContext(loop);
        OpenUtau.Core.Util.Preferences.Default.PreRender = false;   // 背景的預先渲染會和輸出混音互相干擾
        ToolsManager.Inst.Initialize();
        DocManager.Inst.Initialize(Thread.CurrentThread, TaskScheduler.FromCurrentSynchronizationContext());
        DocManager.Inst.PostOnUIThread = delegate(Action action) { loop.Add(action); };
        var watcher = new Watcher();
        DocManager.Inst.AddSubscriber(watcher);

        // 暫存資料夾裡只有這次要發佈的聲庫；專案裡原本指定的歌手一律換成它
        SingerManager.Inst.Initialize();
        var singer = SingerManager.Inst.Singers.Values.FirstOrDefault();
        if (singer == null) throw new Failure("OpenUtau 讀不到聲庫包裡的歌手");
        foreach (Match m in Regex.Matches(File.ReadAllText(Arg("USTX")), @"^[- ] singer: (.+?)\r?$", RegexOptions.Multiline))
            SingerManager.Inst.Singers[m.Groups[1].Value.Trim('"', '\'')] = singer;

        var project = OpenUtau.Core.Format.Ustx.Load(Arg("USTX"));
        double songEnd = project.timeAxis.TickPosToMsPos(project.EndTick) / 1000;
        int from = project.timeAxis.MsPosToTickPos(Seconds("START", 0) * 1000);
        int to = project.timeAxis.MsPosToTickPos(Math.Min(Seconds("END", songEnd), songEnd) * 1000);
        foreach (var part in project.parts.OfType<UVoicePart>())
            part.notes.RemoveWhere(n => part.position + n.position < from || part.position + n.End > to);
        var parts = project.parts.OfType<UVoicePart>()
            .Where(p => p.notes.Count > 0 && !project.tracks[p.trackNo].Muted).ToList();
        if (parts.Count == 0) throw new Failure("這個範圍裡沒有音符；整首歌長 " + Text(songEnd) + " 秒");
        var silent = parts.Where(p => project.tracks[p.trackNo].Singer != singer).Select(p => p.DisplayName).ToList();
        if (silent.Count > 0) throw new Failure("這些片段的音軌沒有選歌手：" + string.Join("、", silent));

        // 改用聲庫的曲線時，先清掉專案裡原本的，換氣和停頓處才不會留下舊的音高
        bool ownPitch = Arg("PITCH") == "bank";
        if (ownPitch) foreach (var part in parts) part.curves.RemoveAll(c => c.abbr == PITD);

        DocManager.Inst.ExecuteCmd(new LoadProjectNotification(project));
        project.ValidateFull();
        loop.RunUntil(delegate {
            return parts.All(p => watcher.Phonemized.Contains(p) && p.phonemes.Count > 0)
                && (DateTime.UtcNow - watcher.LastPhonemized).TotalSeconds > 1.5;
        }, 180, "轉換音素");

        // 「-」和「R」是收尾和休止記號，本來就不發聲
        var bad = parts.SelectMany(p => p.phonemes.Where(x => x.Error && x.Parent != null && x.Parent.lyric != "-" && x.Parent.lyric != "R")
            .Select(x => x.Parent.lyric + "（" + Text(project.timeAxis.TickPosToMsPos(p.position + x.position) / 1000) + " 秒）")).ToList();
        if (bad.Count > 0) throw new Failure("有 " + bad.Count + " 個音符無法轉成音素：" + string.Join("、", bad.Take(10))
            + "。請確認歌詞和音素器符合這個聲庫的語言");

        if (ownPitch) LoadBankPitch(project, parts, loop);

        var task = PlaybackManager.Inst.RenderMixdown(project, Arg("OUT"));
        loop.RunUntil(delegate { return task.IsCompleted; }, 1200, "渲染");
        if (watcher.Errors.Count > 0) throw new Failure("OpenUtau 回報錯誤：" + string.Join("\n", watcher.Errors));
        Console.WriteLine("RANGE " + Text(parts.Min(p => project.timeAxis.TickPosToMsPos(p.position + p.notes.Min.position)) / 1000)
            + " " + Text(parts.Max(p => project.timeAxis.TickPosToMsPos(p.position + p.notes.Max.End)) / 1000));
    }
}

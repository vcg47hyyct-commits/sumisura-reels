"""Footage library (beeldbank) for reels: scan clips, make contact sheets, keep a searchable index.

The index lives on Luca's Mac next to the footage (never in this public repo):
    ~/Sumisura/Reels/Footage/index.json
Inbox for new iPhone clips (iCloud Drive):
    ~/Library/Mobile Documents/com~apple~CloudDocs/Beelden Iphone claude/

Usage
    python3 engine/footage.py scan <dir> [<dir> ...] --index INDEX [--sheets DIR] [--map LOCAL=DEVICE]
        Adds every new video (by file name + size) to the index with technical info and a contact sheet.
        --map rewrites paths when the clips were staged from the Mac (LOCAL prefix -> DEVICE prefix),
        so the index always holds the real path on the Mac.
    python3 engine/footage.py todo --index INDEX
        Lists clips without a description (Claude looks at the contact sheet and fills them in).
    python3 engine/footage.py tag <id> --index INDEX --topic T --desc "..." [--tags a,b] [--best 2.0-5.5] [--face]
    python3 engine/footage.py find <words...> --index INDEX [--topic T]
        Search by topic / tags / description: used when picking real footage that matches a study.
    python3 engine/footage.py proxy <id> --index INDEX --out DIR [--src PATH] [--range 2-8]
        Light 1080x1920 30 fps SDR copy of the best part (iPhone originals can be several GB).

Topics = the folders in Reels/Footage: sauna-cycling, ijsbad, contrast, ademhaling, shiftwave, red-light,
ihht, testing-vo2max, testing-kracht, gym-training, luca-gezicht, center-sfeer.
"""
import argparse, hashlib, json, os, subprocess, sys
from datetime import datetime

VIDEO_EXT = (".mov", ".mp4", ".m4v")
TOPICS = ["sauna-cycling", "ijsbad", "contrast", "ademhaling", "shiftwave", "red-light", "ihht",
          "testing-vo2max", "testing-kracht", "gym-training", "luca-gezicht", "center-sfeer"]


def load(p):
    if os.path.exists(p):
        with open(p) as f:
            return json.load(f)
    return {"updated": None, "clips": {}}


def save(idx, p):
    idx["updated"] = datetime.now().isoformat(timespec="seconds")
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    tmp = p + ".tmp"
    with open(tmp, "w") as f:
        json.dump(idx, f, indent=1, ensure_ascii=False)
    os.replace(tmp, p)


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path],
                         capture_output=True, text=True)
    if out.returncode:
        raise RuntimeError(out.stderr.strip()[:200])
    j = json.loads(out.stdout)
    v = next((s for s in j["streams"] if s.get("codec_type") == "video"), {})
    w, h = v.get("width", 0), v.get("height", 0)
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd:
            rot = int(sd["rotation"])
    rot = int((v.get("tags") or {}).get("rotate", rot) or 0)
    if abs(rot) in (90, 270):
        w, h = h, w
    num, den = (v.get("r_frame_rate") or "0/1").split("/")
    fps = round(float(num) / float(den or 1), 2) if float(den or 1) else 0
    tr = v.get("color_transfer", "")
    return dict(duration=round(float(j["format"].get("duration", 0)), 2), width=w, height=h, fps=fps,
                vertical=h > w, hdr=tr in ("arib-std-b67", "smpte2084"), codec=v.get("codec_name"),
                created=(j["format"].get("tags") or {}).get("creation_time"))


def contact_sheet(path, dur, hdr, out, n=4):
    """n frames side by side (small), SDR, for a quick look at what the clip shows."""
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tm = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
          "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,") if hdr else ""
    times = [dur * (i + .5) / n for i in range(n)]
    inputs, parts = [], []
    for i, t in enumerate(times):
        inputs += ["-ss", f"{t:.2f}", "-i", path]
        parts.append(f"[{i}:v]{tm}scale=-2:480,setsar=1,drawtext=text='{t:.1f}s':x=10:y=10:fontsize=28:"
                     f"fontcolor=white:box=1:boxcolor=black@0.5[v{i}]")
    fc = ";".join(parts) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"hstack=inputs={n}[o]"
    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", fc, "-map", "[o]", "-frames:v", "1",
                                                     "-q:v", "4", out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode and tm:  # zscale missing: retry without tonemap
        return contact_sheet(path, dur, False, out, n)
    return r.returncode == 0


def clip_id(name, size):
    return hashlib.sha1(f"{name}:{size}".encode()).hexdigest()[:10]


def cmd_scan(a):
    idx = load(a.index)
    maps = [m.split("=", 1) for m in (a.map or [])]
    added = 0
    for d in a.dirs:
        for root, dirs, files in os.walk(os.path.expanduser(d)):
            dirs[:] = [x for x in dirs if not x.startswith(('_', '.'))]  # skip _proxies, _sheets
            for fn in sorted(files):
                if not fn.lower().endswith(VIDEO_EXT) or fn.startswith("."):
                    continue
                p = os.path.join(root, fn)
                size = os.path.getsize(p)
                cid = clip_id(fn, size)
                dev = p
                for lo, de in maps:
                    if dev.startswith(lo):
                        dev = de + dev[len(lo):]
                if cid in idx["clips"]:
                    idx["clips"][cid]["path"] = dev
                    continue
                try:
                    info = probe(p)
                except Exception as e:
                    print(f"skip {fn}: {e}"); continue
                folder = os.path.basename(root)
                sheet = os.path.join(a.sheets, cid + ".jpg") if a.sheets else None
                if sheet:
                    contact_sheet(p, info["duration"], info["hdr"], sheet)
                idx["clips"][cid] = dict(id=cid, file=fn, path=dev, size_mb=round(size / 1e6, 1), **info,
                                         topic=folder if folder in TOPICS else None, desc="", tags=[], best=None,
                                         face=False, used_in=[], added=datetime.now().isoformat(timespec="seconds"),
                                         sheet=os.path.basename(sheet) if sheet else None)
                added += 1
                print(f"+ {cid} {fn} {info['duration']}s {info['width']}x{info['height']}"
                      f"{' HDR' if info['hdr'] else ''}")
    save(idx, a.index)
    print(f"{added} new, {len(idx['clips'])} total")


def cmd_todo(a):
    idx = load(a.index)
    todo = [c for c in idx["clips"].values() if not c["desc"]]
    for c in todo:
        print(f"{c['id']}  {c['file']}  {c['duration']}s  sheet={c['sheet']}")
    print(f"{len(todo)} without description")


def cmd_tag(a):
    idx = load(a.index)
    c = idx["clips"].get(a.id)
    if not c:
        sys.exit(f"unknown id {a.id}")
    if a.topic:
        if a.topic not in TOPICS:
            sys.exit(f"topic must be one of {TOPICS}")
        c["topic"] = a.topic
    if a.desc: c["desc"] = a.desc
    if a.tags: c["tags"] = [t.strip() for t in a.tags.split(",") if t.strip()]
    if a.best:
        s, e = a.best.split("-"); c["best"] = [float(s), float(e)]
    if a.face: c["face"] = True
    save(idx, a.index)
    print(json.dumps(c, ensure_ascii=False, indent=1))


def cmd_find(a):
    idx = load(a.index)
    words = [w.lower() for w in a.words]
    hits = []
    for c in idx["clips"].values():
        if a.topic and c["topic"] != a.topic:
            continue
        hay = " ".join([c["topic"] or "", c["desc"], " ".join(c["tags"]), c["file"]]).lower()
        score = sum(w in hay for w in words) if words else 1
        if score:
            hits.append((score, c))
    for score, c in sorted(hits, key=lambda x: (-x[0], x[1]["file"])):
        best = f" best={c['best'][0]}-{c['best'][1]}s" if c["best"] else ""
        print(f"{c['id']}  [{c['topic']}] {c['desc'] or '(no description)'}  {c['duration']}s{best}\n    {c['path']}")
    print(f"{len(hits)} hits")


def cmd_proxy(a):
    """Small 1080x1920 / 30 fps / H.264 / SDR copy of the best part of a clip (iPhone files are often GBs).
    Run on the Mac side; the proxy is what gets staged to the render machine and copied into footage/."""
    idx = load(a.index)
    c = idx["clips"].get(a.id)
    if not c:
        sys.exit(f"unknown id {a.id}")
    src = os.path.expanduser(a.src or c["path"])
    s, e = (c["best"] or [0, min(c["duration"], 20)])
    if a.range:
        s, e = map(float, a.range.split("-"))
    e = min(e, s + a.max)
    os.makedirs(a.out, exist_ok=True)
    out = os.path.abspath(os.path.join(a.out, f"{c['topic'] or 'clip'}_{c['id']}.mp4"))
    tm = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
          "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,") if c["hdr"] else ""
    vf = (f"{tm}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p")
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.2f}", "-i", src, "-t", f"{e - s:.2f}", "-vf", vf,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "128k",
           "-movflags", "+faststart", out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-400:])
    c["proxy"] = out if not a.map else out.replace(a.map.split("=", 1)[0], a.map.split("=", 1)[1])
    save(idx, a.index)
    print(f"{out}  {os.path.getsize(out) / 1e6:.1f} MB  ({s:.1f}-{e:.1f}s)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan"); s.add_argument("dirs", nargs="+"); s.add_argument("--index", required=True)
    s.add_argument("--sheets"); s.add_argument("--map", action="append"); s.set_defaults(f=cmd_scan)
    t = sub.add_parser("todo"); t.add_argument("--index", required=True); t.set_defaults(f=cmd_todo)
    g = sub.add_parser("tag"); g.add_argument("id"); g.add_argument("--index", required=True)
    g.add_argument("--topic"); g.add_argument("--desc"); g.add_argument("--tags"); g.add_argument("--best")
    g.add_argument("--face", action="store_true"); g.set_defaults(f=cmd_tag)
    f = sub.add_parser("find"); f.add_argument("words", nargs="*"); f.add_argument("--index", required=True)
    f.add_argument("--topic"); f.set_defaults(f=cmd_find)
    x = sub.add_parser("proxy"); x.add_argument("id"); x.add_argument("--index", required=True)
    x.add_argument("--out", required=True); x.add_argument("--src", help="override source path (e.g. mounted)")
    x.add_argument("--range"); x.add_argument("--max", type=float, default=20.0); x.add_argument("--map")
    x.set_defaults(f=cmd_proxy)
    a = ap.parse_args(); a.f(a)


if __name__ == "__main__":
    main()

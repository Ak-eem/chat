"""
Miva LMS archiver: saves every course's documents and Vimeo lecture videos
into  Desktop\\Miva Archive\\<Course>\\<NN - Section>\\...

Usage (from any folder):
    python miva_archive.py --list            # scan only, show what would be saved
    python miva_archive.py                   # download everything
    python miva_archive.py --no-videos       # documents only
    python miva_archive.py --course MTH      # only courses whose name contains "MTH"
    python miva_archive.py --quality 1080    # max video height (default 720)

Login: put your MoodleSession cookie in session.txt next to this script
(see README.txt). Re-running is safe: finished files are skipped.
"""
import argparse
import html
import json
import re
import socket
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

import requests
from bs4 import BeautifulSoup

LMS = "https://lms.miva.university"
TOOL = Path(__file__).resolve().parent
ROOT = TOOL.parent
FFMPEG = r"C:\ffmpeg\bin"
LOG = TOOL / "log.txt"

DOC_EXT = {".pdf", ".doc", ".docx", ".ppt", ".pptx", ".pps", ".ppsx", ".xls", ".xlsx",
           ".csv", ".txt", ".rtf", ".odt", ".odp", ".epub", ".zip", ".rar", ".7z",
           ".mp4", ".mp3", ".m4a", ".wav"}
SKIP_SCAN = {"forum", "quiz", "chat", "choice", "feedback", "attendance", "bigbluebuttonbn",
             "zoom", "label", "subsection", "lti", "workshop", "glossary", "data", "survey"}

VIMEO_RE = re.compile(r"(?:player\.vimeo\.com/video/|vimeo\.com/(?:video/)?)(\d{5,})"
                      r"(?:/([0-9a-f]{6,})|\?[^\"'\s<>]*?\bh=([0-9a-f]{6,}))?")
YT_RE = re.compile(r"(?:youtube(?:-nocookie)?\.com/(?:embed/|watch\?v=|shorts/)|youtu\.be/)"
                   r"([A-Za-z0-9_-]{11})")


class SessionExpired(Exception):
    pass


def log(msg):
    print(msg, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")


def wait_online():
    """Block until the LMS and Vimeo can be looked up again."""
    waited = False
    while True:
        try:
            for host in ("lms.miva.university", "player.vimeo.com"):
                socket.getaddrinfo(host, 443)
            break
        except OSError:
            if not waited:
                log("    internet is down; waiting for it to come back...")
                waited = True
            time.sleep(15)
    if waited:
        log("    internet is back; carrying on")


def safe(name, limit=70):
    name = html.unescape(name or "").strip()
    name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', " ", name)
    name = re.sub(r"\s+", " ", name).strip(" .")
    if len(name) > limit:
        name = name[:limit].rstrip(" .")
    return name or "Untitled"


# --------------------------------------------------------------------------- session

def make_session():
    f = TOOL / "session.txt"
    if not f.exists() or not f.read_text(encoding="utf-8").strip():
        sys.exit("session.txt is missing or empty. See README.txt for how to fill it.")
    raw = f.read_text(encoding="utf-8").strip().splitlines()[0].strip()
    name, value = raw.split("=", 1) if "=" in raw else ("MoodleSession", raw)
    s = requests.Session()
    s.headers["User-Agent"] = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                               "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
    s.cookies.set(name.strip(), value.strip(), domain="lms.miva.university", path="/")
    return s


def get(s, url, **kw):
    for attempt in range(3):
        time.sleep(0.3 + attempt * 5)
        wait_online()
        try:
            r = s.get(urljoin(LMS, url), timeout=(20, 45), **kw)
            break
        except (requests.Timeout, requests.ConnectionError):
            if attempt == 2:
                raise
    if "/cas/login" in r.url or "/login/index.php" in r.url:
        raise SessionExpired()
    return r


def ajax(s, sesskey, method, args):
    r = s.post(f"{LMS}/lib/ajax/service.php?sesskey={sesskey}&info={method}",
               json=[{"index": 0, "methodname": method, "args": args}], timeout=60)
    data = r.json()
    if isinstance(data, dict) or data[0].get("error"):
        raise RuntimeError(f"{method} failed: {str(data)[:300]}")
    return data[0]["data"]


# --------------------------------------------------------------------------- discovery

def list_courses(s, sesskey, home_html):
    try:
        data = ajax(s, sesskey, "core_course_get_enrolled_courses_by_timeline_classification",
                    {"offset": 0, "limit": 0, "classification": "all", "sort": "fullname"})
        courses = [(c["id"], c["fullname"]) for c in data["courses"]]
        if courses:
            return courses
    except Exception as e:
        log(f"  (course list via ajax failed: {e}; falling back to page scrape)")
    found = {}
    for page in (home_html, get(s, "/my/courses.php").text):
        soup = BeautifulSoup(page, "html.parser")
        for a in soup.select('a[href*="/course/view.php?id="]'):
            cid = int(re.search(r"id=(\d+)", a["href"]).group(1))
            title = a.get_text(" ", strip=True)
            if title and cid != 1:
                found.setdefault(cid, title)
    return sorted(found.items(), key=lambda x: x[1])


def course_structure(s, sesskey, cid):
    """Return [(section_number, section_title, [cm dicts])]."""
    try:
        state = json.loads(ajax(s, sesskey, "core_courseformat_get_state", {"courseid": cid}))
        cms = {str(c["id"]): c for c in state["cm"]}
        out = []
        for sec in state["section"]:
            items = [cms[str(i)] for i in sec.get("cmlist", []) if str(i) in cms]
            out.append((sec.get("number", len(out)), sec.get("title") or f"Section {len(out)}",
                        [{"id": int(c["id"]), "name": c.get("name", ""), "mod": c.get("module", ""),
                          "url": c.get("url")} for c in items]))
        return out
    except Exception as e:
        log(f"  (course state via ajax failed: {e}; parsing course page)")
    soup = BeautifulSoup(get(s, f"/course/view.php?id={cid}").text, "html.parser")
    out = []
    for i, sec in enumerate(soup.select("li.section, li.course-section")):
        t = sec.select_one(".sectionname, h3")
        cms = []
        for act in sec.select("li.activity"):
            a = act.select_one("a[href*='/mod/']")
            m = re.search(r"modtype_(\w+)", " ".join(act.get("class", [])))
            if a and m:
                cms.append({"id": int(re.search(r"id=(\d+)", a["href"]).group(1)),
                            "name": a.get_text(" ", strip=True), "mod": m.group(1),
                            "url": a["href"]})
        out.append((i, t.get_text(" ", strip=True) if t else f"Section {i}", cms))
    return out


def find_media(page_html, base_url):
    """Return (video_urls, document_urls) found in a page."""
    text = html.unescape(page_html)
    videos, docs = [], []
    for m in VIMEO_RE.finditer(text):
        vid, h = m.group(1), m.group(2) or m.group(3)
        u = f"https://player.vimeo.com/video/{vid}" + (f"?h={h}" if h else "")
        if not any(f"/video/{vid}" in v for v in videos):
            videos.append(u)
    for m in YT_RE.finditer(text):
        u = f"https://www.youtube.com/watch?v={m.group(1)}"
        if u not in videos:
            videos.append(u)
    soup = BeautifulSoup(page_html, "html.parser")
    main = soup.select_one("#region-main, [role=main]") or soup
    for tag in main.select("a[href], iframe[src], object[data], embed[src], source[src]"):
        u = tag.get("href") or tag.get("src") or tag.get("data")
        if not u:
            continue
        u = urljoin(base_url, u)
        if "pluginfile.php" not in u and not urlparse(u).netloc.endswith("miva.university"):
            continue
        ext = Path(unquote(urlparse(u).path)).suffix.lower()
        if ext in DOC_EXT and u.split("?")[0] not in [d.split("?")[0] for d in docs]:
            docs.append(u)
    return videos, docs


# --------------------------------------------------------------------------- download

def filename_from(resp, fallback):
    cd = resp.headers.get("Content-Disposition", "")
    m = re.search(r"filename\*=UTF-8''([^;]+)", cd) or re.search(r'filename="?([^";]+)"?', cd)
    name = unquote(m.group(1)) if m else unquote(Path(urlparse(resp.url).path).name)
    return name or fallback


def save_file(s, url, folder, prefix, stats, fallback="file"):
    """Download url into folder as '<prefix> - <server filename>'."""
    try:
        r = get(s, url, stream=True)
        r.raise_for_status()
        ctype = r.headers.get("Content-Type", "")
        if "text/html" in ctype:
            r.close()
            return r.url  # caller may want to scan it
        name = filename_from(r, fallback)
        stem, ext = Path(name).stem, Path(name).suffix
        dest = folder / f"{prefix} - {safe(stem, 80)}{ext}"
        if dest.exists():
            stats["skipped"] += 1
            r.close()
            return None
        folder.mkdir(parents=True, exist_ok=True)
        part = dest.with_suffix(dest.suffix + ".part")
        with part.open("wb") as f:
            for chunk in r.iter_content(1 << 16):
                f.write(chunk)
        part.replace(dest)
        stats["files"] += 1
        log(f"    saved  {dest.relative_to(ROOT)}")
    except SessionExpired:
        raise
    except Exception as e:
        stats["errors"].append(f"{url}: {e}")
        log(f"    ERROR  {url}: {e}")
    return None


def save_html(page_html, title, folder, prefix, stats):
    soup = BeautifulSoup(page_html, "html.parser")
    main = soup.select_one("#region-main, [role=main]")
    if not main or len(main.get_text(strip=True)) < 200:
        return
    dest = folder / f"{prefix} - {safe(title, 80)}.html"
    if dest.exists():
        return
    folder.mkdir(parents=True, exist_ok=True)
    dest.write_text(f"<!doctype html><meta charset='utf-8'><title>{html.escape(title)}</title>"
                    f"<body style='font-family:sans-serif;max-width:900px;margin:2em auto'>"
                    f"{main}</body>", encoding="utf-8")
    stats["pages"] += 1


def download_video(job, quality, stats, tag=""):
    url, folder, prefix = job
    folder.mkdir(parents=True, exist_ok=True)
    # Download under a short name (Windows paths are limited to ~260 characters),
    # then move the finished file into its course folder.
    tmp = TOOL / "tmp" / re.sub(r"\W+", "", url.split("?")[0])[-16:]
    tmp.mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, "-m", "yt_dlp", url,
           "--referer", LMS + "/", "--add-header", f"Origin:{LMS}",
           "-f", f"bv*[height<={quality}]+ba/b[height<={quality}]/bv*+ba/b",
           "--merge-output-format", "mp4", "--ffmpeg-location", FFMPEG,
           "-o", str(tmp / "v.%(ext)s"),
           "--print-to-file", "%(title)s", str(tmp / "title.txt"),
           "--download-archive", str(TOOL / "videos_done.txt"),
           "--no-overwrites", "--retries", "10",
           "--fragment-retries", "10", "--abort-on-unavailable-fragments",
           "--concurrent-fragments", "4", "--no-warnings", "--progress", "--newline",
           "--progress-delta", "10",
           "--progress-template", f"download:[video {tag}] %(progress._default_template)s"]
    log(f"    video  {url}  ->  {folder.relative_to(ROOT)}")
    for attempt in range(3):
        wait_online()
        rc = subprocess.run(cmd).returncode
        if rc == 0:
            break
        time.sleep(20)
    done = tmp / "v.mp4"
    if rc != 0:
        stats["errors"].append(f"video {url} (in {folder.relative_to(ROOT)}) exit {rc}")
        log(f"    ERROR  video failed: {url}")
        return
    if not done.exists():
        return  # already downloaded on an earlier run
    t = tmp / "title.txt"
    title = t.read_text(encoding="utf-8").splitlines()[-1] if t.exists() else ""
    title = re.sub(r"\.(mp4|mov|m4v)$", "", title, flags=re.I)
    room = max(20, 250 - len(str(folder)) - 5)
    dest = folder / (safe(f"{prefix} - {safe(title, 80)}", room) + ".mp4")
    n = 2
    while dest.exists():
        dest = folder / (safe(f"{prefix} - {safe(title, 80)}", room - 4) + f" ({n}).mp4")
        n += 1
    done.replace(dest)
    t.unlink(missing_ok=True)
    tmp.rmdir()
    stats["videos"] += 1
    log(f"    saved  {dest.relative_to(ROOT)}")


# --------------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true", help="scan only, download nothing")
    ap.add_argument("--no-videos", action="store_true")
    ap.add_argument("--course", default="", help="only courses whose name contains this")
    ap.add_argument("--quality", type=int, default=720)
    ap.add_argument("--parallel", type=int, default=3, help="videos to download at once")
    a = ap.parse_args()

    s = make_session()
    try:
        home = get(s, "/my/").text
    except SessionExpired:
        sys.exit("Not logged in: the cookie in session.txt is wrong or expired. "
                 "Log in to the LMS in Chrome again and copy a fresh MoodleSession value.")
    m = re.search(r'"sesskey":"(\w+)"', home)
    if not m:
        sys.exit("Logged in page looks unexpected (no sesskey found).")
    sesskey = m.group(1)

    courses = [c for c in list_courses(s, sesskey, home) if a.course.lower() in c[1].lower()]
    log(f"Found {len(courses)} course(s).")
    stats = {"files": 0, "skipped": 0, "pages": 0, "videos": 0, "errors": []}
    video_jobs, manifest, seen_videos = [], [], set()

    try:
        for cid, cname in courses:
            cdir = ROOT / safe(cname, 60)
            log(f"\n== {cname}")
            for num, stitle, cms in course_structure(s, sesskey, cid):
                sdir = cdir / f"{int(num):02d} - {safe(stitle, 50)}"
                entry = {"course": cname, "section": stitle, "items": []}

                # embeds placed directly in the section (labels, summaries)
                try:
                    sec_html = get(s, f"/course/view.php?id={cid}&section={num}").text
                    el = BeautifulSoup(sec_html, "html.parser").select_one(
                        f"#section-{num}, [data-number='{num}']")
                    if el:  # only this section's own content, without its activity list
                        for act in el.select("li.activity:not(.modtype_label)"):
                            act.decompose()
                        sec_html = f"<div role='main'>{el}</div>"
                    vids, docs = find_media(sec_html, LMS)
                except SessionExpired:
                    raise
                except Exception:
                    vids, docs = [], []
                for k, v in enumerate(vids, 1):
                    video_jobs.append((v, sdir, f"00.{k:02d}"))
                    entry["items"].append(f"[video] section embed {v}")
                for k, d in enumerate(docs, 1):
                    entry["items"].append(f"[doc] section file {d}")
                    if not a.list:
                        save_file(s, d, sdir, f"00.{k:02d}", stats)

                for i, cm in enumerate(cms, 1):
                  try:
                    mod, name, cmid = cm["mod"], cm["name"], cm["id"]
                    prefix = f"{i:02d}"
                    entry["items"].append(f"[{mod}] {name}")
                    page_html, page_url = None, None

                    if mod == "resource":
                        if a.list:
                            continue
                        page_url = save_file(s, f"/mod/resource/view.php?id={cmid}&redirect=1",
                                             sdir, f"{prefix} - {safe(name, 40)}", stats)
                        if page_url:  # it showed an HTML wrapper; scan it
                            page_html = get(s, page_url).text
                    elif mod == "url":
                        r = get(s, f"/mod/url/view.php?id={cmid}&redirect=1",
                                allow_redirects=False)
                        target = r.headers.get("Location", "")
                        if VIMEO_RE.search(target) or YT_RE.search(target):
                            video_jobs.append((find_media(target, LMS)[0][0], sdir,
                                               f"{prefix} - {safe(name, 40)}"))
                        elif Path(unquote(urlparse(target).path)).suffix.lower() in DOC_EXT:
                            entry["items"].append(f"    [doc] {unquote(target.split('/')[-1])}")
                            if not a.list:
                                save_file(s, target, sdir, prefix, stats)
                        elif target and "lms.miva.university" not in target and not a.list:
                            sdir.mkdir(parents=True, exist_ok=True)
                            (sdir / f"{prefix} - {safe(name, 80)}.url").write_text(
                                f"[InternetShortcut]\nURL={target}\n", encoding="utf-8")
                        elif not target:
                            page_html = get(s, f"/mod/url/view.php?id={cmid}").text
                    elif mod == "book":
                        page_html = get(s, f"/mod/book/tool/print/index.php?id={cmid}").text
                    elif mod in SKIP_SCAN:
                        continue
                    else:
                        page_html = get(s, cm.get("url") or f"/mod/{mod}/view.php?id={cmid}").text

                    if page_html:
                        vids, docs = find_media(page_html, LMS)
                        sub = sdir / f"{prefix} - {safe(name, 50)}" if mod == "folder" else sdir
                        for k, v in enumerate(vids, 1):
                            tag = prefix if len(vids) == 1 else f"{prefix}.{k:02d}"
                            video_jobs.append((v, sdir, f"{tag} - {safe(name, 40)}"))
                            entry["items"].append(f"    [video] {v}")
                        for k, d in enumerate(docs, 1):
                            entry["items"].append(f"    [doc] {unquote(d.split('/')[-1])}")
                            if not a.list:
                                save_file(s, d, sub, prefix if mod == "folder" else f"{prefix}.{k:02d}", stats)
                        if mod in ("page", "book") and not a.list:
                            save_html(page_html, name, sdir, prefix, stats)
                  except SessionExpired:
                    raise
                  except Exception as e:
                    stats["errors"].append(f"{cname} / {stitle} / {cm.get('name')}: {e}")
                    log(f"    skipped {cm.get('mod')} '{cm.get('name')}' ({type(e).__name__})")

                manifest.append(entry)
                n_v = sum(1 for x in entry["items"] if "[video]" in x)
                log(f"  {sdir.name}: {len(cms)} items, {n_v} video(s)")

            # this course's videos now, so every finished course is complete
            jobs = []
            for v, d, p in video_jobs:
                key = re.sub(r"\?.*", "", v)
                if key not in seen_videos:
                    seen_videos.add(key)
                    jobs.append((v, d, p))
            video_jobs.clear()
            log(f"  {cname}: {len(jobs)} video(s) to fetch")
            if not a.list and not a.no_videos:
                def run(item):
                    n, job = item
                    log(f"  [video {n}/{len(jobs)} of {cname}]")
                    try:
                        download_video(job, a.quality, stats, str(n))
                    except Exception as e:
                        stats["errors"].append(f"video {job[0]}: {e}")
                        log(f"    ERROR  video failed: {job[0]} ({e})")

                with ThreadPoolExecutor(max_workers=max(1, a.parallel)) as pool:
                    list(pool.map(run, enumerate(jobs, 1)))
    except SessionExpired:
        log("\nYour LMS login expired mid-scan. Copy a fresh MoodleSession into session.txt "
            "and run again; finished files are skipped.")
        sys.exit(1)

    # de-duplicate videos (same clip embedded twice)
    (TOOL / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False),
                                        encoding="utf-8")
    log(f"\nAll courses done: {len(seen_videos)} unique video(s). Manifest in _tool\\manifest.json")

    log(f"\nDONE. files saved: {stats['files']}, already had: {stats['skipped']}, "
        f"pages saved: {stats['pages']}, videos: {stats['videos']}, errors: {len(stats['errors'])}")
    for e in stats["errors"]:
        log("  ! " + e)


if __name__ == "__main__":
    main()

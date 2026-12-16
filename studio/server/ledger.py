"""作品フォルダの台帳（project.yaml と shots.yaml）を読む。

画面もAIも、この台帳だけを見て動く。ここでは読むだけで、書き換えはしない（STEP 2 で追加）。
"""

import os
import re

import yaml

CUT_ID = re.compile(r"^C\d{2,3}$")
STATUSES = ("done", "now", "todo")
MEDIA_DIRS = ("refs", "assets", "audio")
IMAGE_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg")


class LedgerError(Exception):
    """台帳が読めないときのエラー。画面にそのまま出す。"""

    def __init__(self, file, message, line=None):
        self.file = file
        self.line = line
        self.message = message
        where = "%s の %d行目" % (file, line) if line else file
        super().__init__("%s：%s" % (where, message))

    def to_dict(self):
        return {"file": self.file, "line": self.line, "message": self.message, "text": str(self)}


def list_works(works_dir):
    """作品フォルダの一覧。project.yaml があるフォルダだけ。"""
    if not os.path.isdir(works_dir):
        return []
    out = []
    for name in sorted(os.listdir(works_dir)):
        path = os.path.join(works_dir, name)
        if os.path.isfile(os.path.join(path, "project.yaml")):
            out.append(name)
    return out


def _read_yaml(work_dir, name):
    path = os.path.join(work_dir, name)
    if not os.path.isfile(path):
        raise LedgerError(name, "ファイルがありません")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        line = mark.line + 1 if mark is not None else None
        problem = getattr(e, "problem", None) or "書き方が正しくありません"
        raise LedgerError(name, "読めません（%s）" % problem, line)
    if data is None:
        data = {}
    if not isinstance(data, dict):
        raise LedgerError(name, "いちばん外側は「名前: 値」の形にしてください")
    return data


def _num(value, file, where):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise LedgerError(file, "%s は数字で書いてください（いま：%r）" % (where, value))
    return float(value)


def _list_files(work_dir, sub):
    base = os.path.join(work_dir, sub)
    out = []
    if not os.path.isdir(base):
        return out
    for root, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for fn in sorted(files):
            if fn.startswith("."):
                continue
            rel = os.path.relpath(os.path.join(root, fn), work_dir).replace(os.sep, "/")
            out.append({"path": rel, "name": fn, "folder": os.path.dirname(rel),
                        "image": fn.lower().endswith(IMAGE_EXT)})
    return out


def load_work(works_dir, name):
    """作品1つ分を読み、画面に渡す形にまとめる。読めないときは LedgerError。"""
    work_dir = os.path.join(works_dir, name)
    if not os.path.isfile(os.path.join(work_dir, "project.yaml")):
        raise LedgerError("project.yaml", "作品フォルダ「%s」が見つかりません" % name)

    project = _read_yaml(work_dir, "project.yaml")
    shots = _read_yaml(work_dir, "shots.yaml")
    warnings = []

    title = project.get("title")
    if not title:
        raise LedgerError("project.yaml", "title（作品名）がありません")

    stages = []
    for i, st in enumerate(project.get("stages") or []):
        if not isinstance(st, dict) or not st.get("name"):
            raise LedgerError("project.yaml", "stages の %d番目に name がありません" % (i + 1))
        status = st.get("status", "todo")
        if status not in STATUSES:
            raise LedgerError("project.yaml", "stages の「%s」の status は done / now / todo のどれかです" % st["name"])
        stages.append({"name": str(st["name"]), "status": status, "gate": st.get("gate") or "",
                       "next": st.get("next") or "", "done_when": st.get("done_when") or ""})

    beats = []
    beat_ids = set()
    for i, b in enumerate(shots.get("beats") or []):
        if not isinstance(b, dict) or not b.get("id"):
            raise LedgerError("shots.yaml", "beats の %d番目に id がありません" % (i + 1))
        bid = str(b["id"])
        beat_ids.add(bid)
        beats.append({"id": bid, "text": b.get("text") or ""})

    cuts = []
    seen = set()
    raw_cuts = shots.get("cuts") or []
    if not isinstance(raw_cuts, list):
        raise LedgerError("shots.yaml", "cuts は「- id: C01」の並びで書いてください")
    for i, c in enumerate(raw_cuts):
        if not isinstance(c, dict):
            raise LedgerError("shots.yaml", "cuts の %d番目が「名前: 値」の形になっていません" % (i + 1))
        cid = str(c.get("id") or "")
        if not CUT_ID.match(cid):
            raise LedgerError("shots.yaml", "cuts の %d番目の id は C01 のように書いてください（いま：%r）" % (i + 1, c.get("id")))
        if cid in seen:
            raise LedgerError("shots.yaml", "カット %s が2回出てきます" % cid)
        seen.add(cid)
        dur = _num(c.get("duration", 0), "shots.yaml", "%s の duration（尺・秒）" % cid)
        if dur <= 0:
            warnings.append("%s の尺がまだ決まっていません" % cid)
        beat = str(c["beat"]) if c.get("beat") is not None else ""
        if beat and beat_ids and beat not in beat_ids:
            warnings.append("%s の beat「%s」が beats にありません" % (cid, beat))
        lines = []
        for ln in c.get("lines") or []:
            if isinstance(ln, dict):
                lines.append({"who": str(ln.get("who") or ""), "text": str(ln.get("text") or "")})
            else:
                lines.append({"who": "", "text": str(ln)})
        image = c.get("image") or ""
        if image and not os.path.isfile(os.path.join(work_dir, image)):
            warnings.append("%s の画像 %s が見つかりません" % (cid, image))
            image_ok = False
        else:
            image_ok = bool(image)
        cuts.append({"id": cid, "beat": beat, "what": c.get("what") or "", "camera": c.get("camera") or "",
                     "duration": dur, "lines": lines, "image": image if image_ok else "", "image_path": image,
                     "note": c.get("note") or ""})

    return {
        "name": name,
        "project": {"title": str(title), "kind": project.get("kind") or "", "style": project.get("style") or "",
                    "engine": project.get("engine") or "", "fps": project.get("fps"),
                    "resolution": project.get("resolution") or "", "stages": stages},
        "beats": beats,
        "cuts": cuts,
        "total": round(sum(c["duration"] for c in cuts), 2),
        "library": {d: _list_files(work_dir, d) for d in MEDIA_DIRS},
        "warnings": warnings,
    }


def ledger_files(works_dir, name):
    """変化を見張るファイル（台帳と、素材フォルダ）。"""
    work_dir = os.path.join(works_dir, name)
    paths = [os.path.join(work_dir, "project.yaml"), os.path.join(work_dir, "shots.yaml")]
    for d in MEDIA_DIRS + ("cuts",):
        base = os.path.join(work_dir, d)
        if os.path.isdir(base):
            for root, dirs, files in os.walk(base):
                paths.append(root)
                paths.extend(os.path.join(root, fn) for fn in files)
    return paths

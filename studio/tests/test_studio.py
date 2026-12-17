"""台帳の読み込みとサーバーの確かめ。  python -m unittest discover -s studio/tests"""

import json
import os
import shutil
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

STUDIO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, STUDIO)

from server import app, ledger  # noqa: E402

SAMPLE = os.path.join(STUDIO, "sample")
NAME = "転校生_第1話"


class WorkDir(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        shutil.copytree(os.path.join(SAMPLE, NAME), os.path.join(self.tmp, NAME))
        self.shots = os.path.join(self.tmp, NAME, "shots.yaml")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def edit(self, old, new):
        with open(self.shots, encoding="utf-8") as f:
            text = f.read()
        self.assertIn(old, text)
        with open(self.shots, "w", encoding="utf-8") as f:
            f.write(text.replace(old, new, 1))


class LedgerTest(WorkDir):
    def test_sample_reads(self):
        d = ledger.load_work(self.tmp, NAME)
        self.assertEqual(d["project"]["title"], "転校生がやってくる（第1話）")
        self.assertEqual([c["id"] for c in d["cuts"]], ["C01", "C02", "C03"])
        self.assertEqual(d["total"], 15.5)
        self.assertEqual(d["cuts"][0]["image"], "cuts/C01/v1.svg")
        self.assertEqual(d["cuts"][2]["image"], "")
        self.assertEqual(d["warnings"], [])
        self.assertEqual([f["name"] for f in d["library"]["refs"]], ["朝の配色.svg"])
        self.assertEqual(d["library"]["assets"], [])  # .keep は数えない

    def test_hand_edit_shows(self):  # STEP 1 の確かめ方：手で書き換えると反映される
        self.edit("duration: 4.5", "duration: 3.0")
        d = ledger.load_work(self.tmp, NAME)
        self.assertEqual(d["cuts"][1]["duration"], 3.0)
        self.assertEqual(d["total"], 14.0)

    def test_broken_yaml_reports_line(self):
        self.edit("    what: ハナが走ってくる", "    what: [ハナが走ってくる")
        with self.assertRaises(ledger.LedgerError) as cm:
            ledger.load_work(self.tmp, NAME)
        self.assertEqual(cm.exception.file, "shots.yaml")
        self.assertIsNotNone(cm.exception.line)

    def test_duplicate_and_bad_values(self):
        self.edit("  - id: C02", "  - id: C01")
        with self.assertRaises(ledger.LedgerError):
            ledger.load_work(self.tmp, NAME)

    def test_duration_must_be_number(self):
        self.edit("duration: 5.0", "duration: 五秒")
        with self.assertRaises(ledger.LedgerError) as cm:
            ledger.load_work(self.tmp, NAME)
        self.assertIn("C03", str(cm.exception))

    def test_missing_image_is_warning(self):
        self.edit("image: cuts/C02/v1.svg", "image: cuts/C02/v9.png")
        d = ledger.load_work(self.tmp, NAME)
        self.assertEqual(d["cuts"][1]["image"], "")
        self.assertTrue(any("C02" in w for w in d["warnings"]))


class ServerBase(WorkDir):
    def setUp(self):
        super().setUp()
        self.srv = app.Server(("127.0.0.1", 0), self.tmp)
        self.port = self.srv.server_address[1]
        self.th = threading.Thread(target=self.srv.serve_forever, kwargs={"poll_interval": 0.1}, daemon=True)
        self.th.start()

    def tearDown(self):
        self.srv.stopping = True
        self.srv.shutdown()
        self.srv.server_close()
        super().tearDown()

    def get(self, path, host=None):
        req = urllib.request.Request("http://127.0.0.1:%d%s" % (self.port, path))
        if host:
            req.add_header("Host", host)
        with urllib.request.urlopen(req, timeout=3) as r:
            return r.status, r.read()


class ServerTest(ServerBase):
    def test_ping_and_project(self):
        s, b = self.get("/api/ping")
        self.assertEqual(json.loads(b)["app"], "anime-studio")
        s, b = self.get("/api/project?work=" + urllib.request.quote(NAME))
        j = json.loads(b)
        self.assertTrue(j["ok"])
        self.assertEqual(len(j["data"]["cuts"]), 3)

    def test_files_and_web(self):
        s, b = self.get("/files/%s/cuts/C01/v1.svg" % urllib.request.quote(NAME))
        self.assertIn(b"<svg", b)
        s, b = self.get("/")
        self.assertIn("制作スタジオ".encode("utf-8"), b)
        s, b = self.get("/vendor/preact-htm.js")
        self.assertEqual(s, 200)

    def test_no_escape_from_folders(self):
        for p in ("/files/%s/../../etc/passwd" % urllib.request.quote(NAME), "/../server/app.py", "/files/..%2f..%2fetc/passwd"):
            with self.assertRaises(urllib.error.HTTPError) as cm:
                self.get(p)
            self.assertEqual(cm.exception.code, 404)

    def test_other_hosts_refused(self):
        with self.assertRaises(urllib.error.HTTPError) as cm:
            self.get("/api/ping", host="evil.example:80")
        self.assertEqual(cm.exception.code, 403)

    def test_other_port_refused(self):  # ポート番号まで合わないと断る
        with self.assertRaises(urllib.error.HTTPError) as cm:
            self.get("/api/ping", host="127.0.0.1:1")
        self.assertEqual(cm.exception.code, 403)

    def test_broken_ledger_is_reported(self):
        self.edit("    what: ハナが走ってくる", "    what: [ハナが走ってくる")
        s, b = self.get("/api/project?work=" + urllib.request.quote(NAME))
        j = json.loads(b)
        self.assertFalse(j["ok"])
        self.assertEqual(j["error"]["file"], "shots.yaml")


class ManageTest(ServerBase):
    """アプリ管理（/__anime-studio/）と、その安全対策。"""

    def post(self, path, origin=True, token=True, host=None):
        req = urllib.request.Request("http://127.0.0.1:%d%s" % (self.port, path), data=b"", method="POST")
        if origin:
            req.add_header("Origin", origin if isinstance(origin, str) else "http://127.0.0.1:%d" % self.port)
        if token:
            req.add_header("X-Anime-Studio-Token", token if isinstance(token, str) else app.TOKEN)
        if host:
            req.add_header("Host", host)
        try:
            with urllib.request.urlopen(req, timeout=3) as r:
                return r.status
        except urllib.error.HTTPError as e:
            return e.code

    def test_ping_and_info(self):
        j = json.loads(self.get("/__anime-studio/ping")[1])
        self.assertEqual((j["app"], j["version"], j["pid"]), ("anime-studio", app.VERSION, os.getpid()))
        s, b = self.get("/__anime-studio/info")
        j = json.loads(b)
        self.assertEqual(j["token"], app.TOKEN)
        for k in ("version", "commit", "date", "can_update"):
            self.assertIn(k, j)

    def test_info_has_no_cors(self):  # 合言葉をほかのサイトに読ませない
        req = urllib.request.Request("http://127.0.0.1:%d/__anime-studio/info" % self.port, headers={"Origin": "https://evil.example"})
        with urllib.request.urlopen(req, timeout=3) as r:
            self.assertIsNone(r.headers.get("Access-Control-Allow-Origin"))

    def test_update_status(self):
        j = json.loads(self.get("/__anime-studio/update-status")[1])
        self.assertIn(j["state"], ("idle", "running", "done", "failed"))

    def test_post_needs_origin_and_token(self):
        self.assertEqual(self.post("/__anime-studio/stop", token=False), 403)
        self.assertEqual(self.post("/__anime-studio/stop", token="wrong"), 403)
        self.assertEqual(self.post("/__anime-studio/stop", origin=False), 403)
        self.assertEqual(self.post("/__anime-studio/stop", origin="https://evil.example"), 403)
        self.assertEqual(self.post("/__anime-studio/stop", origin="http://127.0.0.1:1"), 403)
        self.assertEqual(self.post("/__anime-studio/stop", host="evil.example:%d" % self.port), 403)
        self.assertEqual(self.post("/__anime-studio/update", token=False), 403)
        self.assertEqual(self.post("/api/shutdown", token=False), 404)  # 合言葉なしで止められた古い窓口はもうない
        self.assertEqual(json.loads(self.get("/api/ping")[1])["app"], "anime-studio")  # まだ動いている

    def test_stop(self):
        self.assertEqual(self.post("/__anime-studio/stop", origin="http://localhost:%d" % self.port), 200)
        self.th.join(5)
        self.assertFalse(self.th.is_alive())


class GitMessageTest(unittest.TestCase):
    def test_explain(self):
        from server import manage
        self.assertIn("インターネット", manage.explain("fatal: unable to access 'https://x/': Could not resolve host: x"))
        self.assertIn("枝分かれ", manage.explain("fatal: Not possible to fast-forward, aborting."))
        self.assertIn("書き換えた", manage.explain("error: Your local changes to the following files would be overwritten by merge"))


class ShortcutTest(unittest.TestCase):
    def test_icons_exist(self):
        import shortcuts
        self.assertEqual([it[1] for it in shortcuts.ITEMS], ["start"])  # アイコンは「開く」1つだけ
        for ext in (".png", ".ico", ".icns"):
            self.assertTrue(os.path.isfile(os.path.join(STUDIO, "icons", "studio" + ext)), ext)

    def test_mac_apps(self):
        import plistlib
        import shortcuts
        tmp = tempfile.mkdtemp()
        try:
            for old in shortcuts.OLD_NAMES:  # 前の版の「更新」「止める」は片づける
                os.makedirs(os.path.join(tmp, old + ".app", "Contents"))
            made = shortcuts.make_mac(tmp)
            self.assertEqual(len(made), 1)
            self.assertEqual(sorted(os.listdir(tmp)), ["制作スタジオを開く.app"])
            for app in made:
                info = plistlib.load(open(os.path.join(app, "Contents", "Info.plist"), "rb"))
                self.assertEqual(info["CFBundleExecutable"], "run")
                run = os.path.join(app, "Contents", "MacOS", "run")
                self.assertTrue(os.access(run, os.X_OK))
                self.assertTrue(os.path.isfile(os.path.join(app, "Contents", "Resources", "icon.icns")))
                self.assertIn("studio/launcher.py", open(run, encoding="utf-8").read())
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_windows_script(self):
        import shortcuts
        ps = shortcuts.windows_script()
        self.assertEqual(ps.count("$l.Save()"), 1)
        self.assertIn("'制作スタジオを開く.lnk'", ps)
        for old in ("制作スタジオを更新", "制作スタジオを止める"):
            self.assertIn("'%s.lnk'" % old, ps)
        self.assertEqual(ps.count("Remove-Item"), 2)
        for bat in ("ダッシュボードを開く.bat", "アプリを更新.bat", "ダッシュボードを止める.bat"):
            self.assertTrue(os.path.isfile(os.path.join(os.path.dirname(STUDIO), "Windows用", bat)), bat)


if __name__ == "__main__":
    unittest.main()

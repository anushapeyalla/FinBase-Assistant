"""Local HTTP and retrieval smoke tests. Run: python -m unittest test_app"""
import json
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
import app

class AppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import os
        os.environ.pop("FINBASE_MODE", None)
        app.INDEX = app.Index()
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = "http://127.0.0.1:" + str(cls.server.server_port)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def test_home(self):
        with urllib.request.urlopen(self.base, timeout=10) as r:
            self.assertIn(b"Policy Help Desk", r.read())

    def test_answer(self):
        req = urllib.request.Request(self.base + "/api/ask",
            data=json.dumps({"question":"What is the minimum age for a personal loan?"}).encode(),
            headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.load(r)
        self.assertIn("21 years", data["answer"])
        self.assertTrue(data["sources"])
        self.assertEqual(data["sources"][0]["file"], "sample_5.pdf")

    def test_unknown(self):
        result = app.ask("Who won the lunar cheese championship?")
        self.assertIn("could not find", result["answer"])
        self.assertFalse(result["sources"])

if __name__ == "__main__":
    unittest.main()


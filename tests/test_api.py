"""Exercise Flask routes with real ranking and the bundled English resources."""
import unittest

from app import create_app


class ApiTests(unittest.TestCase):
    text = "Teh quick brwon fox jumps over the lazy dgo. I recieve many emails every morning."

    @classmethod
    def setUpClass(cls):
        cls.client = create_app().test_client()

    def check_text(self):
        response = self.client.post("/api/check", json={"text": self.text})
        self.assertEqual(response.status_code, 200)
        return {i["original"]: i for i in response.json["issues"]}

    def test_health(self):
        self.assertEqual(self.client.get("/api/health").json, {"status": "ok", "multilingual": False})

    def test_multiple_sentences(self):
        issues = self.check_text()
        for word in ("brwon", "dgo", "recieve"):
            issue = issues[word]
            self.assertEqual(self.text[issue["start"]:issue["end"]], word)
            self.assertTrue(issue["explanation"])

    def test_accept_reject_and_alternative(self):
        issues = self.check_text()
        self.assertEqual(issues["brwon"]["suggestion"], "brown")
        self.assertIn("dog", [c["word"] for c in issues["dgo"]["candidates"]])
        self.assertNotEqual(issues["dgo"]["suggestion"], "dog")
        choices = {"recieve": "recieve", "dgo": "dog", "brwon": "brown"}
        decisions = [dict(start=issues[w]["start"], end=issues[w]["end"], replacement=r)
                     for w, r in choices.items()]
        response = self.client.post("/api/apply", json={"text": self.text, "decisions": decisions})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["original"], self.text)
        self.assertEqual(response.json["corrected"],
                         "Teh quick brown fox jumps over the lazy dog. I recieve many emails every morning.")

    def test_invalid_text(self):
        for text in ("  ", 42, None):
            with self.subTest(text=text):
                response = self.client.post("/api/check", json={"text": text})
                self.assertEqual(response.status_code, 400)
                self.assertIn("error", response.json)

    def test_invalid_choice(self):
        issue = self.check_text()["brwon"]
        for start in (issue["start"], -1):
            with self.subTest(start=start):
                decision = dict(start=start, end=issue["end"], replacement="purple")
                response = self.client.post("/api/apply", json={"text": self.text, "decisions": [decision]})
                self.assertEqual(response.status_code, 400)
                self.assertIn("error", response.json)


if __name__ == "__main__":
    unittest.main()

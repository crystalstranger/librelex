import unittest
import standup as s

TEXT = ("See Obergefell v. Hodges, 576 U.S. 644 (2015). Also Smith v. Jones, 999 U.S. 111 (2020), "
        "and 29 U.S.C. § 2615. Also Roe v. Wade, 410 U.S. 113 (1973).")

def fake(text, token):
    def span(c):
        i = text.index(c); return i, i + len(c)
    a, b = span("576 U.S. 644"), span("999 U.S. 111")
    c = span("410 U.S. 113")
    return [
        {"citation": "576 U.S. 644", "start_index": a[0], "end_index": a[1], "status": 200,
         "clusters": [{"case_name": "Obergefell v. Hodges", "court": "scotus", "date_filed": "2015-06-26", "absolute_url": "/opinion/1/x/"}]},
        {"citation": "999 U.S. 111", "start_index": b[0], "end_index": b[1], "status": 404, "clusters": []},
        {"citation": "410 U.S. 113", "start_index": c[0], "end_index": c[1], "status": 200,
         "clusters": [{"case_name": "Obergefell v. Hodges", "court": "scotus", "date_filed": "2015-06-26", "absolute_url": "/opinion/1/x/"}]},
    ]

class T(unittest.TestCase):
    def test_flow(self):
        rows, new = s.check_citations(TEXT, "tok", lookup=fake)
        st = {r["citation"]: r["status"] for r in rows}
        self.assertEqual(st["576 U.S. 644"], "VERIFIED")
        self.assertEqual(st["999 U.S. 111"], "UNVERIFIED")
        self.assertEqual(st["410 U.S. 113"], "CONFLICT")
        self.assertIn("576 U.S. 644", new)
        self.assertIn("[CITATION REMOVED: 999 U.S. 111", new)
        self.assertNotIn("Smith v. Jones, 999", new)
        self.assertIn("[CITATION REMOVED: 410 U.S. 113", new)
        self.assertIn("[UNVERIFIED: not checked]", new)
        out = s.assemble_output(new, rows)
        self.assertIn("NOT READY TO FILE", out)
        self.assertIn("Open each cited case or statute yourself", out)

    def test_clean(self):
        rows, new = s.check_citations("No law here.", "t", lookup=lambda t, k: [])
        out = s.assemble_output(new, rows)
        self.assertNotIn("NOT READY", out)

if __name__ == "__main__":
    unittest.main()

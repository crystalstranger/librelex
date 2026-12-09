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

class Manual(unittest.TestCase):
    TEXT = ("See Smith v. Jones, 999 U.S. 111 (2020). Also Doe v. Acme Corp., No. 1:23-cv-456 "
            "(D. Md. Jan. 5, 2024). Also Wrong v. Name, 998 U.S. 222 (2019).")

    def lookup(self, text, token):
        out = []
        for c, st in (("999 U.S. 111", 404), ("998 U.S. 222", 404)):
            i = text.index(c)
            out.append({"citation": c, "start_index": i, "end_index": i + len(c), "status": st, "clusters": []})
        return out

    def auths(self):
        return [
            {"file": "smith.txt", "text": s._norm("Smith v. Jones 999 U.S. 111 opinion text"), "declared": []},
            {"file": "doe.txt", "text": s._norm("Doe v. Acme Corp. opinion"),
             "declared": ["Doe v. Acme Corp., No. 1:23-cv-456 (D. Md. Jan. 5, 2024)"]},
            {"file": "other.txt", "text": s._norm("Totally Different v. Case 998 U.S. 222"), "declared": []},
        ]

    def test_user_supplied_and_override(self):
        rows, new = s.check_citations(self.TEXT, "t", lookup=self.lookup, authorities=self.auths())
        st = {r["citation"]: r["status"] for r in rows}
        self.assertEqual(st["999 U.S. 111"], "VERIFIED (user-supplied)")
        self.assertTrue(any(r["status"] == "VERIFIED (user-supplied)" and "Doe" in r["citation"] for r in rows))
        # name does not match the file, so it is NOT accepted
        self.assertEqual(st["998 U.S. 222"], "UNVERIFIED")
        self.assertIn("[CITATION REMOVED: 998 U.S. 222", new)
        self.assertIn("999 U.S. 111", new)
        # explicit override
        rows, new = s.check_citations(self.TEXT, "t", lookup=self.lookup, authorities=self.auths(),
                                      overrides={"998 U.S. 222": "my PACER copy"})
        st = {r["citation"]: r["status"] for r in rows}
        self.assertEqual(st["998 U.S. 222"], "USER OVERRIDE")
        out = s.assemble_output(new, rows)
        self.assertIn("USER OVERRIDE", out)
        self.assertIn("NOT checked by anyone", out)
        self.assertNotIn("NOT READY TO FILE", out)
        self.assertIn("998 U.S. 222", new)


if __name__ == "__main__":
    unittest.main()

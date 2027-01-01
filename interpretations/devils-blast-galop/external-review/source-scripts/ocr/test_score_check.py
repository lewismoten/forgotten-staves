import unittest
from xml.etree import ElementTree as ET
from score_check import scan


def note(p="B", d=2, pre="", post=""):
    return f"<note>{pre}<pitch><step>{p}</step><octave>4</octave></pitch><duration>{d}</duration>{post}</note>"


def part(body, id="P1"):
    return f'<part id="{id}"><measure number="1"><attributes><divisions>2</divisions><key><fifths>-1</fifths></key><time><beats>2</beats><beat-type>4</beat-type></time></attributes>{body}</measure></part>'


def check(body, plan=None):
    return scan(ET.fromstring("<score-partwise>" + body + "</score-partwise>"), plan)[
        "counts"
    ]


class Audit(unittest.TestCase):
    def test_natural(self):
        self.assertEqual(
            check(part(note(post="<accidental>natural</accidental>") + note())), {}
        )

    def test_missing_cancel(self):
        self.assertEqual(check(part(note() * 2)), {"key_check": 1})

    def test_duplicate(self):
        self.assertIn(
            "duplicate_chord_pitch",
            check(part(note("C", 4) + note("C", 4, "<chord/>"))),
        )

    def test_tie(self):
        self.assertIn(
            "unmatched_start", check(part(note("C", 4, post='<tie type="start"/>')))
        )

    def test_timed_tie(self):
        self.assertEqual(
            check(
                part(
                    note("C", post='<tie type="start"/>')
                    + note("C", post='<tie type="stop"/>')
                )
            ),
            {},
        )

    def test_overlap(self):
        self.assertIn(
            "overlap",
            check(
                part(
                    note("C", 4)
                    + "<backup><duration>4</duration></backup>"
                    + note("C", 4)
                )
            ),
        )

    def test_grace(self):
        self.assertEqual(
            check(
                part(
                    "<note><grace/><pitch><step>D</step><octave>5</octave></pitch></note>"
                    + note("C", 4)
                )
            ),
            {},
        )

    def test_split(self):
        self.assertEqual(check(part(note("C", 1)), {"partial": {"1": "1/2"}}), {})

    def test_over(self):
        self.assertIn("over", check(part(note("C", 5))))

    def test_parts(self):
        self.assertIn(
            "duration_disagreement",
            check(part(note("C", 4)) + part(note("D", 2), "P2")),
        )

    def test_empty(self):
        self.assertIn("empty", check(part("")))

    def test_incomplete(self):
        self.assertIn(
            "early_voice",
            check(
                part(
                    note("C", 4)
                    + "<backup><duration>4</duration></backup>"
                    + note("E", 2, post="<voice>2</voice>")
                )
            ),
        )

    def test_map(self):
        self.assertIn(
            "navigation", check(part(note("C", 4)), {"boundaries": {"ending_start": 2}})
        )

    def test_page(self):
        from page_check import systems

        self.assertEqual(
            systems(
                ET.fromstring(
                    '<part><measure/><measure/><measure><print new-system="yes"/></measure></part>'
                )
            ),
            [2, 1],
        )

    def test_drift(self):
        a = part(note("C", 4)).replace(
            "</part>", '<measure number="2">' + note("D", 4) + "</measure></part>"
        )
        b = a.replace("P1", "P2").replace("duration>4", "duration>5", 1)
        self.assertEqual(check(a + b)["append_drift"], 1)

    def test_partial_pair(self):
        a = part(note("C", 1)).replace(
            "</part>", '<measure number="2">' + note("D", 3) + "</measure></part>"
        )
        self.assertEqual(check(a, {"partial": {"1": "1/2", "2": "3/2"}}), {})


if __name__ == "__main__":
    unittest.main()

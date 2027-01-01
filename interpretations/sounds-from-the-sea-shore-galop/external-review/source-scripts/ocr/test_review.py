import unittest
from review import read, parse, fmt
from score_check import scan
from xml.etree.ElementTree import fromstring


def sample(extra="", d=6):
    return fromstring(
        f"""<score-partwise><part id="P"><measure number="1"><attributes><divisions>6</divisions><key number="2"><fifths>1</fifths></key><staves>2</staves></attributes><note><pitch><step>F</step><octave>4</octave></pitch><duration>{d}</duration><type>quarter</type>{extra}<staff>1</staff></note></measure></part></score-partwise>"""
    )


class Tests(unittest.TestCase):
    def test_keys(self):
        self.assertEqual(read(sample())[1], [(1, 1, 1, None), (1, 1, 2, 1)])
        issues = scan(sample())["counts"]
        self.assertIn("split_keys", issues)
        self.assertNotIn("key_check", issues)

    def test_dot(self):
        self.assertTrue(read(sample("<dot/>"))[2])
        self.assertFalse(read(sample("<dot/>", 9))[2])

    def test_tuplet(self):
        self.assertFalse(
            read(
                sample(
                    "<time-modification><actual-notes>3</actual-notes><normal-notes>2</normal-notes></time-modification>",
                    4,
                )
            )[2]
        )

    def test_duration_signature(self):
        self.assertNotEqual(fmt(read(sample())[0][1]), fmt(read(sample(d=4))[0][1]))


if __name__ == "__main__":
    unittest.main()

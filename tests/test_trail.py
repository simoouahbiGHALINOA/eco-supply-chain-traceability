import unittest
from dataclasses import replace

from eco_supply_chain_traceability import append_event, verify_trail


class TrailTests(unittest.TestCase):
    def test_appends_and_verifies_a_chain(self) -> None:
        trail = append_event([], timestamp="t1", actor="warehouse", action="packed")
        trail = append_event(trail, timestamp="t2", actor="carrier", action="collected")
        self.assertTrue(verify_trail(trail))
        self.assertEqual(trail[1].previous_hash, trail[0].digest)

    def test_detects_tampering_and_rejects_empty_fields(self) -> None:
        trail = append_event([], timestamp="t1", actor="warehouse", action="packed")
        self.assertFalse(verify_trail([replace(trail[0], action="changed")]))
        with self.assertRaises(ValueError):
            append_event(trail, timestamp="", actor="carrier", action="collected")


if __name__ == "__main__":
    unittest.main()

"""Comprobaciones de resultados, fronteras y eventos de la demo."""
import unittest
from demo_ipv8 import address, split_address, render, local_prefix, discover_02


class DemoTests(unittest.TestCase):
    def test_known_vector(self):
        self.assertEqual(address(64496, "192.0.2.1"), 0x0000FBF0C0000201)
        self.assertEqual(split_address(0x0000FBF0C0000201), (64496, "192.0.2.1"))

    def test_notations(self):
        self.assertEqual(render(64496, "192.0.2.1", "02"), "0.0.251.240.192.0.2.1")
        self.assertEqual(render(64496, "192.0.2.1"), "64496-192.0.2.1")
        self.assertEqual(render(0, "192.0.2.1"), "0-192.0.2.1")

    def test_render_threshold(self):
        self.assertEqual(render(2**24-1, "192.0.2.1"), "16777215-192.0.2.1")
        self.assertEqual(render(2**24, "192.0.2.1"), "1.0.0.0-192.0.2.1")

    def test_extremes(self):
        for rn, la in [(0, "0.0.0.0"), (2**32-1, "255.255.255.255")]:
            self.assertEqual(split_address(address(rn, la)), (rn, la))

    def test_invalid_inputs(self):
        for rn in (-1, 2**32, True, 1.5):
            with self.assertRaises(ValueError): address(rn, "192.0.2.1")
        with self.assertRaises(ValueError): address(64496, "192.0.2.999")
        with self.assertRaises(ValueError): render(0, "192.0.2.1", "04")
        for value in (-1, 2**64, True):
            with self.assertRaises(ValueError): split_address(value)

    def test_prefix(self):
        self.assertEqual(local_prefix(64496, "192.0.2.1/24"), "64496-192.0.2.0/24")
        with self.assertRaises(ValueError): local_prefix(64496, "192.0.2.1/33")

    def test_discovery(self):
        for inputs, expected in [((10, 5), (10, 8)), ((None, 10), (60, 4)),
                                 ((100, 10), (60, 4)), ((None, None), (None, None)),
                                 ((201, None), (None, None)), ((60, 10), (60, 4)),
                                 ((200, None), (200, 8))]:
            with self.subTest(inputs=inputs): self.assertEqual(discover_02(*inputs), expected)
        with self.assertRaises(ValueError): discover_02(-1)


if __name__ == "__main__":
    unittest.main()

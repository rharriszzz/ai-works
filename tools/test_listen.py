"""Synthetic tests only. Run with python3 -m unittest discover -s tools."""
import unittest

import numpy as np

from listen import grid_phase, key_candidates, pitch, pulse, repeats, track_features


class ListeningTests(unittest.TestCase):
    def test_octave_ambiguity(self):
        attacks = np.zeros(1200)
        attacks[::50] = 1
        self.assertEqual(grid_phase(np.arange(1200)/100, attacks, 120), 0.)
        rates = dict(pulse(attacks))
        self.assertIn(120, rates)
        self.assertIn(60, rates)

    def test_silence_and_tone(self):
        silence = np.zeros(960)
        self.assertIsNone(pitch(silence))
        self.assertEqual(pulse(silence), [])
        self.assertAlmostEqual(pitch(np.sin(2*np.pi*220*np.arange(960)/12000)), 220, delta=3)

    def test_return_and_bounds(self):
        c = np.random.default_rng(2).random((12, 4000))
        c[:, 2300:3500] = c[:, 100:1300]
        self.assertEqual(set(repeats(c, 1)[:2]), {(1., 1.), (23., 1.)})
        self.assertEqual(set(repeats(c, 2, 9)[:2]), {(2., 1.), (24., 1.)})
        with self.assertRaises(ValueError):
            repeats(c, 2, 0)
        self.assertEqual(repeats(c*0, 1), [])
        with self.assertRaises(ValueError):
            repeats(c, 35)

    def test_short_tail(self):
        t, a, c = track_features(np.zeros(360001))
        self.assertEqual(key_candidates(c), [])
        self.assertEqual(len(t), 3001)
        self.assertEqual(len(t), len(a))
        self.assertEqual(c.shape, (12, len(t)))

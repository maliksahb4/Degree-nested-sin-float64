import ctypes
import math
import os
import unittest
import Sine_engine as se

SO_PATH = os.path.join(os.path.dirname(__file__), "libsine.so")


class TestDegreeTrigEngine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lib = ctypes.CDLL(SO_PATH)
        cls.lib.sin_deg_c.argtypes = [ctypes.c_double]
        cls.lib.sin_deg_c.restype = ctypes.c_double
        cls.lib.cos_deg_c.argtypes = [ctypes.c_double]
        cls.lib.cos_deg_c.restype = ctypes.c_double
        cls.lib.tan_deg_c.argtypes = [ctypes.c_double]
        cls.lib.tan_deg_c.restype = ctypes.c_double

    def test_special_angles(self):
        self.assertEqual(se.sin_deg(0.0), 0.0)
        self.assertEqual(se.sin_deg(30.0), 0.5)
        self.assertEqual(se.sin_deg(90.0), 1.0)
        self.assertEqual(se.cos_deg(60.0), 0.5)
        self.assertEqual(se.tan_deg(45.0), 1.0)

    def test_q1_accuracy_py_and_c(self):
        max_py_err = 0.0
        max_c_err = 0.0
        max_py_c_diff = 0.0
        for i in range(10001):
            d = 90.0 * i / 10000
            ref = math.sin(math.radians(d))
            py_val = se.sin_deg(d)
            c_val = self.lib.sin_deg_c(d)
            max_py_err = max(max_py_err, abs(py_val - ref))
            max_c_err = max(max_c_err, abs(c_val - ref))
            max_py_c_diff = max(max_py_c_diff, abs(py_val - c_val))
        self.assertLessEqual(max_py_err, 5e-16)
        self.assertLessEqual(max_c_err, 5e-16)
        self.assertLessEqual(max_py_c_diff, 5e-16)

    def test_full_circle_and_large_angles(self):
        samples = [-1e6 + 2e6 * i / 2000 for i in range(2001)]
        max_err = 0.0
        for d in samples:
            rem = d % 360.0
            if rem < 0.0:
                rem += 360.0
            ref = math.sin(math.radians(rem))
            max_err = max(max_err, abs(se.sin_deg(d) - ref))
        self.assertLessEqual(max_err, 5e-16)

    def test_nan_and_inf(self):
        self.assertTrue(math.isnan(se.sin_deg(math.nan)))
        self.assertTrue(math.isnan(se.sin_deg(math.inf)))
        self.assertTrue(math.isnan(self.lib.sin_deg_c(math.nan)))
        self.assertTrue(math.isnan(self.lib.sin_deg_c(math.inf)))


if __name__ == "__main__":
    unittest.main()

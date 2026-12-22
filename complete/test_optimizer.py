import unittest
from unittest.mock import patch

import pulp
from run_optimizer import choose_solver


class SolverTests(unittest.TestCase):
    def test_fallback(self):
        with patch.object(pulp.HiGHS, "available", return_value=False), patch.object(pulp.PULP_CBC_CMD, "available", return_value=True):
            self.assertIsInstance(choose_solver(), pulp.PULP_CBC_CMD)

    def test_missing_solvers(self):
        with patch.object(pulp.HiGHS, "available", return_value=False), patch.object(pulp.PULP_CBC_CMD, "available", return_value=False):
            with self.assertRaisesRegex(RuntimeError, "highspy"):
                choose_solver()

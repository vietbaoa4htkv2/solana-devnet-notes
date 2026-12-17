import unittest
import sol_rpc


class T(unittest.TestCase):
    def test_conversion(self):
        self.assertEqual(sol_rpc.lamports_to_sol(2_500_000_000), 2.5)

    def test_usage_returns_1(self):
        self.assertEqual(sol_rpc.main(["x"]), 1)


if __name__ == "__main__":
    unittest.main()

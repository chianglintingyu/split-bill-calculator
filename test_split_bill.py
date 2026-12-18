import unittest

from split_bill import (EXPENSES, MEMBERS, average_share, make_report,
                        member_balances, settle, total_amount)


class SplitBillTests(unittest.TestCase):
    def test_total_and_average(self):
        self.assertEqual(total_amount(EXPENSES), 1950)
        self.assertEqual(average_share(EXPENSES, MEMBERS), 650)

    def test_settle(self):
        self.assertEqual(settle(EXPENSES, MEMBERS),
                         [("小華", "小明", 350), ("小美", "小明", 200)])

    def test_balances_sum_to_zero_with_remainder(self):
        expenses = [{"payer": "小明", "item": "點心", "amount": 100}]
        self.assertEqual(sum(member_balances(expenses, MEMBERS).values()), 0)

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            make_report([{"payer": "小明", "item": "退款", "amount": -50}], MEMBERS)

    def test_unknown_payer(self):
        with self.assertRaises(ValueError):
            settle([{"payer": "路人", "item": "晚餐", "amount": 100}], MEMBERS)


if __name__ == "__main__":
    unittest.main()

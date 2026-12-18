"""分帳計算機：計算聚餐、出遊的共同支出。"""

MEMBERS = ["小明", "小華", "小美"]

EXPENSES = [
    {"payer": "小明", "item": "晚餐", "amount": 1200},
    {"payer": "小華", "item": "飲料", "amount": 300},
    {"payer": "小美", "item": "車資", "amount": 450},
]


def total_amount(expenses):
    """加總所有支出。"""
    return sum(e["amount"] for e in expenses)


if __name__ == "__main__":
    print(f"總支出：{total_amount(EXPENSES)} 元")

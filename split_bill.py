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


def average_share(expenses, members):
    """計算每人平均應分攤的金額。"""
    return total_amount(expenses) / len(members)


def settle(expenses, members):
    """算出誰該付給誰多少錢。"""
    share = total_amount(expenses) // len(members)
    balances = {m: -share for m in members}
    for e in expenses:
        balances[e["payer"]] += e["amount"]
    debtors = [[m, -b] for m, b in balances.items() if b < 0]
    creditors = [[m, b] for m, b in balances.items() if b > 0]
    transfers = []
    while debtors and creditors:
        pay = min(debtors[0][1], creditors[0][1])
        transfers.append((debtors[0][0], creditors[0][0], pay))
        debtors[0][1] -= pay
        creditors[0][1] -= pay
        if debtors[0][1] == 0:
            debtors.pop(0)
        if creditors[0][1] == 0:
            creditors.pop(0)
    return transfers


if __name__ == "__main__":
    print(f"總支出：{total_amount(EXPENSES)} 元")
    print(f"每人平均：{average_share(EXPENSES, MEMBERS):.1f} 元")
    for debtor, creditor, amount in settle(EXPENSES, MEMBERS):
        print(f"{debtor} → {creditor}：{amount} 元")

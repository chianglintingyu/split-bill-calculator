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


def validate(expenses, members):
    """檢查成員與支出資料，不合理就丟出 ValueError。"""
    if not members:
        raise ValueError("至少要有一位成員")
    for e in expenses:
        if e["payer"] not in members:
            raise ValueError(f"付款人不在成員名單中：{e['payer']}")
        if type(e["amount"]) is not int or e["amount"] <= 0:
            raise ValueError(f"金額必須是正整數：{e['amount']}")


def settle(expenses, members):
    """算出誰該付給誰多少錢；除不盡的零頭由前幾位成員各多付 1 元。"""
    validate(expenses, members)
    share, extra = divmod(total_amount(expenses), len(members))
    balances = {m: -(share + (i < extra)) for i, m in enumerate(members)}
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

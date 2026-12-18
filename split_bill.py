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


def member_balances(expenses, members):
    """每人淨額：正數代表應收，負數代表應付；零頭由前幾位成員各多付 1 元。"""
    validate(expenses, members)
    share, extra = divmod(total_amount(expenses), len(members))
    balances = {m: -(share + (i < extra)) for i, m in enumerate(members)}
    for e in expenses:
        balances[e["payer"]] += e["amount"]
    return balances


def settle(expenses, members):
    """算出誰該付給誰多少錢。"""
    balances = member_balances(expenses, members)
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


def make_report(expenses, members):
    """整理成完整的分帳報告。"""
    validate(expenses, members)
    lines = ["===== 分帳報告 ====="]
    for e in expenses:
        lines.append(f"{e['item']}：{e['amount']} 元（{e['payer']} 先付）")
    lines.append(f"總支出：{total_amount(expenses)} 元")
    lines.append(f"每人平均：{average_share(expenses, members):.1f} 元")
    for name, balance in member_balances(expenses, members).items():
        status = "應收" if balance > 0 else "應付" if balance < 0 else "結清"
        lines.append(f"{name}：{status} {abs(balance)} 元")
    for debtor, creditor, amount in settle(expenses, members):
        lines.append(f"{debtor} → {creditor}：{amount} 元")
    return "\n".join(lines)


if __name__ == "__main__":
    try:
        print(make_report(EXPENSES, MEMBERS))
    except ValueError as error:
        print(f"資料有誤：{error}")

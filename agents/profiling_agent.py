from tools.financial_tools import savings_rate, emergency_fund

def profiling_agent(data):
    income = data["income"]
    expenses = data["expenses"]

    savings = income - expenses
    rate = savings_rate(income, expenses)

    # 🔥 MONEY HEALTH SCORE
    score = 0

    if rate >= 30:
        score += 40
    elif rate >= 20:
        score += 30
    elif rate >= 10:
        score += 20
    else:
        score += 10

    if expenses < income * 0.7:
        score += 30
    else:
        score += 10

    if savings > 0:
        score += 30

    data["savings"] = savings
    data["savings_rate"] = rate
    data["emergency_fund_required"] = emergency_fund(expenses)
    data["health_score"] = score

    return data
def savings_rate(income, expenses):
    return round(((income - expenses) / income) * 100, 2)

def goal_monthly_saving(goal_amount, months):
    return round(goal_amount / months, 2)

def emergency_fund(expenses):
    return expenses * 6
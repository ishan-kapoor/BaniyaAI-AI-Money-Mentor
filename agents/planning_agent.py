from tools.financial_tools import goal_monthly_saving

def planning_agent(data):
    data["required_saving"] = goal_monthly_saving(
        data["goal_amount"],
        data["months"]
    )
    return data
from agents.intake_agent import intake_agent
from agents.profiling_agent import profiling_agent
from agents.planning_agent import planning_agent
from agents.validation_agent import validation_agent
from agents.explanation_agent import explanation_agent

def main():
    print("=== BANIYA.AI MONEY MENTOR ===")

    income = int(input("Enter monthly income: "))
    expenses = int(input("Enter monthly expenses: "))
    goal_amount = int(input("Enter goal amount: "))
    months = int(input("Enter months to achieve goal: "))

    user_input = f"""
    Income: {income}
    Expenses: {expenses}
    Goal: {goal_amount} in {months} months
    """

    print("\nRunning Agents...\n")

    intake = intake_agent(user_input)

    profile = profiling_agent(intake, income, expenses)

    plan = planning_agent(goal_amount, months)

    validation = validation_agent(profile["savings"], plan["required_saving"])

    explanation = explanation_agent(
        income,
        expenses,
        profile["savings"],
        plan["required_saving"],
        validation["status"]
    )

    print("\n=== FINAL OUTPUT ===")
    print(f"Savings: ₹{profile['savings']}")
    print(f"Savings Rate: {profile['savings_rate']}%")
    print(f"Required Monthly Saving: ₹{plan['required_saving']}")
    print(f"Status: {validation['message']}")

    print("\nAI Explanation:\n")
    print(explanation)

if __name__ == "__main__":
    main()
from llm import ask_llm

def explanation_agent(data):

    prompt = f"""
    You are a financial mentor for young Indian earners.

    Explain clearly:

    - Why the goal is achievable or not
    - What the user is doing right
    - What they should improve

    Keep it:
    - Simple
    - Bullet points
    - Actionable

    DATA:
    Income: {data['income']}
    Expenses: {data['expenses']}
    Savings: {data['savings']}
    Savings Rate: {data['savings_rate']}%
    Required Saving: {data['required_saving']}
    Status: {data['status']}
    """

    data["ai_explanation"] = ask_llm(prompt)
    return data
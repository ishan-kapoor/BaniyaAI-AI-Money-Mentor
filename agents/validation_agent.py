def validation_agent(data):
    if data["savings"] >= data["required_saving"]:
        data["status"] = "achievable"
        data["message"] = "Goal is achievable"
    else:
        data["status"] = "not achievable"
        data["message"] = "Goal is NOT achievable. Reduce expenses or extend timeline."

    return data
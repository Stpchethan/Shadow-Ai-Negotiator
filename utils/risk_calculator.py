def calculate_risk(monthly_cost, active_users, total_users):
    if total_users <= 0:
        return "High"

    usage_ratio = active_users / total_users

    if monthly_cost > 400 and usage_ratio < 0.7:
        return "High"
    elif monthly_cost > 200 and usage_ratio < 0.75:
        return "Medium"
    elif usage_ratio < 0.5:
        return "Medium"

    return "Low"
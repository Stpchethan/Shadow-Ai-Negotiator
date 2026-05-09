def calculate_savings(monthly_cost, total_users, active_users):
    inactive_users = max(total_users - active_users, 0)

    if total_users <= 0:
        return {
            "optimized_cost": monthly_cost,
            "monthly_savings": 0,
            "yearly_savings": 0
        }

    cost_per_user = monthly_cost / total_users
    monthly_savings = inactive_users * cost_per_user
    optimized_cost = monthly_cost - monthly_savings

    return {
        "optimized_cost": round(optimized_cost, 2),
        "monthly_savings": round(monthly_savings, 2),
        "yearly_savings": round(monthly_savings * 12, 2)
    }
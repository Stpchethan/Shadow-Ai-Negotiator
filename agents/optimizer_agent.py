def optimization_suggestions(risk_level):
    if risk_level == "High":
        return [
            "Remove inactive users",
            "Negotiate startup or enterprise discount",
            "Downgrade current plan",
            "Check cheaper alternatives"
        ]

    if risk_level == "Medium":
        return [
            "Reduce unused seats",
            "Switch to annual billing if discount is available",
            "Ask vendor for flexible pricing"
        ]

    return [
        "Current subscription looks mostly optimized",
        "Continue monitoring usage before renewal"
    ]
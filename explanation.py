def generate_explanation(service, user_input):
    reasons = []

    if service["Target_Business_Type"] == user_input["Target_Business_Type"]:
        reasons.append("matches your business type")

    if service["Price_Category"] == user_input["Price_Category"]:
        reasons.append("fits your budget")

    if service["Language_Support"] == user_input["Language_Support"]:
        reasons.append("supports your language")

    if service["Location_Area"] == user_input["Location_Area"]:
        reasons.append("available in your area")

    return "Recommended because it " + ", ".join(reasons)
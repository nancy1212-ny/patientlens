from transformers import pipeline

# Light model only for wording (not thinking)
generator = pipeline("text-generation", model="distilgpt2")

# ----------------------------
# RULE-BASED ANALYSIS
# ----------------------------
def analyze_feedback(feedback_list):

    positives = []
    issues = []

    for text in feedback_list:
        t = text.lower()

        # Positive detection
        if any(word in t for word in ["good", "great", "friendly", "helpful", "clear", "supportive"]):
            positives.append(text)

        # Issue detection
        if any(word in t for word in ["wait", "delay", "long", "crowd", "poor", "problem", "slow"]):
            issues.append(text)

    return positives, issues


# ----------------------------
# SMART SUMMARY (REAL LOGIC)
# ----------------------------
def generate_summary(feedback_list):

    positives, issues = analyze_feedback(feedback_list)

    summary = ""

    if positives:
        summary += "Patients reported positive experiences with doctor communication and staff behavior. "

    if issues:
        summary += "However, recurring concerns include delays and inefficiencies in service delivery, particularly related to waiting time and patient flow. "

    if not positives and not issues:
        summary = "The feedback indicates a neutral experience with no strong positive or negative patterns identified."

    return summary


# ----------------------------
# SENTIMENT (REAL)
# ----------------------------
def generate_sentiment(feedback_list):

    positives, issues = analyze_feedback(feedback_list)

    if positives and issues:
        return "Mixed"
    elif positives:
        return "Positive"
    else:
        return "Negative"


# ----------------------------
# ACTIONABLE INSIGHTS (REAL)
# ----------------------------
def generate_insights(feedback_list):

    _, issues = analyze_feedback(feedback_list)

    insights = []

    for text in issues:
        t = text.lower()

        if "wait" in t or "long" in t:
            insights.append("- Improve appointment scheduling and reduce waiting time")

        if "flow" in t or "crowd" in t:
            insights.append("- Optimize patient flow and queue management")

        if "staff" in t and "poor" in t:
            insights.append("- Provide staff training for better service quality")

    # remove duplicates
    insights = list(dict.fromkeys(insights))

    if not insights:
        insights.append("- Maintain current service quality and monitor patient satisfaction")

    return "\n".join(insights[:4])
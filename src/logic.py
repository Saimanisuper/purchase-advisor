from .llm import call_llm


def analyze_purchase(product, reason, price):
    prompt = f"""
You are helping a friend decide whether to buy something.

Product: {product}
Price: {price}
Reason: "{reason}"

Return STRICT JSON ONLY in this exact format:
{{
  "classification": "need" | "want" | "upgrade",
  "motivation": "rational" | "emotional",
  "urgency": "low" | "medium" | "high",
  "usage_probability": 0.0-1.0,
  "wait_sensible": true | false,
  "advice": "short human advice (2–3 sentences)"
}}
"""
    return call_llm(
        [{"role": "user", "content": prompt}],
        json_mode=True
    )


def decide(result):
    required_keys = [
        "classification",
        "motivation",
        "usage_probability",
        "wait_sensible",
        "advice",
    ]

    for key in required_keys:
        if key not in result:
            raise RuntimeError(f"LLM response missing key: {key}")

    score = 50

    if result["classification"] == "need":
        score += 30
    elif result["classification"] == "want":
        score -= 20

    if result["motivation"] == "emotional":
        score -= 15

    usage = result["usage_probability"]
    if usage >= 0.7:
        score += 15
    elif usage <= 0.3:
        score -= 20

    if result["wait_sensible"]:
        score -= 15

    score = max(0, min(100, score))

    decision = "BUY" if score >= 75 else "WAIT" if score >= 40 else "SKIP"
    return decision, score

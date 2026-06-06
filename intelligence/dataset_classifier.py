from collections import defaultdict

DOMAIN_KEYWORDS = {
    "logistics": [
        "delivery",
        "route",
        "warehouse",
        "shipment",
        "agent",
        "tracking",
    ],
    "retail": [
        "sales",
        "product",
        "customer",
        "revenue",
        "order",
    ],
    "hr": [
        "employee",
        "salary",
        "department",
        "designation",
    ],
    "finance": [
        "transaction",
        "loan",
        "credit",
        "balance",
    ],
}


def classify_dataset(df):
    columns = [c.lower() for c in df.columns]

    scores = defaultdict(int)

    for domain, keywords in DOMAIN_KEYWORDS.items():
        for col in columns:
            for keyword in keywords:
                if keyword in col:
                    scores[domain] += 1

    if not scores:
        return {
            "dataset_type": "general",
            "confidence": 0.0,
        }

    best = max(scores, key=scores.get)

    total = sum(scores.values())

    return {
        "dataset_type": best,
        "confidence": round(scores[best] / total, 2),
    }
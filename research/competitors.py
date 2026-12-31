"""Rank competitor candidates using explicitly reviewed criteria."""


def rank_candidates(candidates: list) -> list:
    ranked = []
    for candidate in candidates:
        if not isinstance(candidate, dict):
            raise ValueError("candidate must be an object")
        name = candidate.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("candidate name is required")
        scores = candidate.get("reviewed_scores", {})
        if not isinstance(scores, dict):
            raise ValueError("reviewed_scores must be an object")
        keys = ("audience_fit", "offer_similarity", "market_overlap")
        for key in keys:
            value = scores.get(key)
            if value is not None and (type(value) is not int or not 0 <= value <= 5):
                raise ValueError(f"{key} must be an integer from 0 to 5 or null")
        complete = all(scores.get(key) is not None for key in keys)
        ranked.append({"name": name.strip(), "score": sum(scores[k] for k in keys)
                       if complete else None, "needs_review": not complete})
    return sorted(ranked, key=lambda x: (x["score"] is None,
                                          -(x["score"] or 0), x["name"].casefold()))

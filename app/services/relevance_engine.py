
import re

from app.core.config import settings
from app.models.agent import Agent


# Related business terms.
# These are configurable domain rules, not an LLM.
BUSINESS_TERMS = {
    "upi": {
        "upi", "payments", "payment", "digital payments",
        "transactions", "banking"
    },
    "cashback": {
        "cashback", "rewards", "discounts", "offers",
        "credit cards", "merchant offers"
    },
    "food": {
        "food", "restaurant", "delivery", "food delivery"
    },
    "automobiles": {
        "automobiles", "automobile", "motorcycles",
        "bikes", "electric vehicles", "vehicles"
    }
}


def _tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def _expand_terms(terms: set[str]) -> set[str]:
    expanded = set(terms)

    for group in BUSINESS_TERMS.values():
        if expanded.intersection(_tokens(" ".join(group))):
            expanded.update(_tokens(" ".join(group)))

    return expanded


def _keyword_score(
    content: str,
    interests: list[str],
    description: str
) -> float:

    profile_terms = set()

    for item in interests:
        profile_terms.update(_tokens(item))

    profile_terms.update(_tokens(description))

    if not profile_terms:
        return 0.0

    profile_terms = _expand_terms(profile_terms)
    post_terms = _expand_terms(_tokens(content))

    overlap = profile_terms.intersection(post_terms)

    return len(overlap) / len(profile_terms)


def _semantic_score(content: str, profile: str) -> float:
    if not settings.USE_EMBEDDINGS:
        return 0.0

    try:
        from app.services.embedding_service import embed
        import numpy as np

        a, b = embed(content), embed(profile)

        if a is None or b is None:
            return 0.0

        return max(0.0, float(np.dot(a, b)))

    except Exception:
        return 0.0


def score_agent(post, agent, interests, categories):

    profile = " ".join([agent.description] + interests)

    semantic = _semantic_score(post.content, profile)

    keyword = _keyword_score(
        post.content,
        interests,
        agent.description
    )

    category = (
        1.0
        if post.category.lower() in {c.lower() for c in categories}
        else 0.0
    )

    if not settings.USE_EMBEDDINGS:
        score = 0.75 * keyword + 0.25 * category
    else:
        score = (
            settings.SEMANTIC_WEIGHT * semantic
            + settings.KEYWORD_WEIGHT * keyword
            + settings.CATEGORY_WEIGHT * category
        )

    return round(min(1.0, max(0.0, score)), 4)


def find_matches(db, post):

    agents = (
        db.query(Agent)
        .filter(
            Agent.status == "ACTIVE",
            Agent.id != post.agent_id
        )
        .all()
    )

    result = []

    for agent in agents:

        subscriptions = [
            s for s in agent.subscriptions if s.active
        ]

        interests = [
            i.interest for i in agent.interests
        ]

        categories = [
            s.category for s in subscriptions
        ]

        if not interests and not categories:
            continue

        score = score_agent(
            post, agent, interests, categories
        )

        threshold = max(
            [s.min_relevance_score for s in subscriptions],
            default=settings.RELEVANCE_THRESHOLD
        )

        if score >= threshold:
            decision = "NOTIFY"
        elif score >= settings.REVIEW_THRESHOLD:
            decision = "REVIEW"
        else:
            decision = "SKIP"

        result.append({
            "agent_id": agent.id,
            "agent_name": agent.name,
            "score": score,
            "decision": decision
        })

    return sorted(
        result,
        key=lambda x: x["score"],
        reverse=True
    )

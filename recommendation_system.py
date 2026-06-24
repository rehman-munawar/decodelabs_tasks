from dataclasses import dataclass


@dataclass
class LearningItem:
    title: str
    category: str
    level: str
    duration: str
    tags: set[str]


ITEMS = [
    LearningItem(
        title="Python Basics for Beginners",
        category="Programming",
        level="Beginner",
        duration="Short",
        tags={"python", "coding", "beginner", "programming", "logic"},
    ),
    LearningItem(
        title="Machine Learning Introduction",
        category="Artificial Intelligence",
        level="Beginner",
        duration="Medium",
        tags={"ai", "machine learning", "data", "prediction", "beginner"},
    ),
    LearningItem(
        title="Deep Learning with Neural Networks",
        category="Artificial Intelligence",
        level="Advanced",
        duration="Long",
        tags={"ai", "deep learning", "neural networks", "advanced", "python"},
    ),
    LearningItem(
        title="Data Analysis with Pandas",
        category="Data Science",
        level="Intermediate",
        duration="Medium",
        tags={"data", "python", "analysis", "pandas", "statistics"},
    ),
    LearningItem(
        title="Web Development with HTML and CSS",
        category="Web Development",
        level="Beginner",
        duration="Short",
        tags={"web", "html", "css", "frontend", "beginner"},
    ),
    LearningItem(
        title="JavaScript Interactive Websites",
        category="Web Development",
        level="Intermediate",
        duration="Medium",
        tags={"web", "javascript", "frontend", "coding", "interactive"},
    ),
    LearningItem(
        title="Cybersecurity Fundamentals",
        category="Security",
        level="Beginner",
        duration="Medium",
        tags={"security", "cybersecurity", "network", "privacy", "beginner"},
    ),
    LearningItem(
        title="Cloud Computing Essentials",
        category="Cloud",
        level="Intermediate",
        duration="Medium",
        tags={"cloud", "aws", "server", "deployment", "network"},
    ),
    LearningItem(
        title="Database Design with SQL",
        category="Database",
        level="Beginner",
        duration="Short",
        tags={"database", "sql", "data", "tables", "query"},
    ),
    LearningItem(
        title="Natural Language Processing Basics",
        category="Artificial Intelligence",
        level="Intermediate",
        duration="Medium",
        tags={"ai", "nlp", "language", "text", "machine learning"},
    ),
]


def normalize_keywords(raw_text: str) -> set[str]:
    """Convert comma-separated user input into clean lowercase keywords."""
    return {
        keyword.strip().lower()
        for keyword in raw_text.split(",")
        if keyword.strip()
    }


def similarity_score(user_preferences: set[str], item: LearningItem) -> float:
    if not user_preferences:
        return 0.0

    matched_tags = user_preferences.intersection(item.tags)
    total_unique_tags = user_preferences.union(item.tags)
    return len(matched_tags) / len(total_unique_tags)


def recommend_items(user_preferences: set[str], limit: int = 5) -> list[tuple[LearningItem, float]]:
    scored_items = []

    for item in ITEMS:
        score = similarity_score(user_preferences, item)
        if score > 0:
            scored_items.append((item, score))

    scored_items.sort(key=lambda result: result[1], reverse=True)
    return scored_items[:limit]


def display_available_keywords() -> None:
    all_tags = sorted({tag for item in ITEMS for tag in item.tags})
    print("\nAvailable interest examples:")
    print(", ".join(all_tags))


def main() -> None:
    print("AI Recommendation Logic Project")
    print("--------------------------------")
    print("This system recommends learning topics based on your interests.")
    display_available_keywords()

    raw_preferences = input("\nEnter your interests separated by commas: ")
    user_preferences = normalize_keywords(raw_preferences)

    recommendations = recommend_items(user_preferences)

    print("\nYour Preferences:")
    print(", ".join(sorted(user_preferences)) if user_preferences else "No preferences entered")

    print("\nRecommended Items:")
    if not recommendations:
        print("No strong match found. Try interests like python, ai, web, data, or security.")
        return

    for index, (item, score) in enumerate(recommendations, start=1):
        percentage = round(score * 100, 2)
        matched_tags = sorted(user_preferences.intersection(item.tags))
        print(f"\n{index}. {item.title}")
        print(f"   Category: {item.category}")
        print(f"   Level: {item.level}")
        print(f"   Duration: {item.duration}")
        print(f"   Similarity Score: {percentage}%")
        print(f"   Matched Interests: {', '.join(matched_tags)}")


if __name__ == "__main__":
    main()

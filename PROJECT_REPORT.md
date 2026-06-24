# Artificial Intelligence Project 3: AI Recommendation Logic

## 1. Introduction

This project is a simple recommendation system that suggests learning topics based on user interests. Recommendation systems are used in many real applications such as YouTube, Netflix, online shopping websites, and learning platforms. The purpose of this project is to understand the basic logic behind recommendations before using complex AI models.

## 2. Objective

The objective of this project is to:

- Take user preferences as input.
- Compare those preferences with available item attributes.
- Calculate a similarity score.
- Recommend the most relevant items to the user.

## 3. Tools and Technology

| Tool | Purpose |
|---|---|
| Python | Programming language used to build the project |
| Dataclass | Used to store learning item data clearly |
| Set operations | Used to match user interests with item tags |
| Jaccard similarity | Used to calculate recommendation score |

## 4. Dataset

The system uses a small built-in dataset of learning items. Each item contains:

- Title
- Category
- Level
- Duration
- Tags

Example item:

```python
LearningItem(
    title="Machine Learning Introduction",
    category="Artificial Intelligence",
    level="Beginner",
    duration="Medium",
    tags={"ai", "machine learning", "data", "prediction", "beginner"},
)
```

## 5. Recommendation Logic

The project uses content-based recommendation logic. This means the system recommends items by comparing the user's interests with the tags of each item.

The similarity score is calculated using this formula:

```text
similarity score = number of matched tags / number of total unique tags
```

For example:

```text
User interests: python, ai, data
Item tags: ai, machine learning, data, prediction, beginner
Matched tags: ai, data
Total unique tags: python, ai, data, machine learning, prediction, beginner
Similarity score: 2 / 6 = 0.33
```

The item with the highest score is shown first.

## 6. Algorithm

1. Store learning items with their attributes and tags.
2. Ask the user to enter interests separated by commas.
3. Convert the input into lowercase keywords.
4. Compare user keywords with each item's tags.
5. Calculate similarity score for each item.
6. Sort all matched items by score in descending order.
7. Display the top recommended items.

## 7. Sample Input

```text
python, ai, data
```

## 8. Sample Output

```text
Recommended Items:

1. Machine Learning Introduction
   Category: Artificial Intelligence
   Level: Beginner
   Duration: Medium
   Similarity Score: 33.33%
   Matched Interests: ai, data

2. Deep Learning with Neural Networks
   Category: Artificial Intelligence
   Level: Advanced
   Duration: Long
   Similarity Score: 33.33%
   Matched Interests: ai, python

3. Data Analysis with Pandas
   Category: Data Science
   Level: Intermediate
   Duration: Medium
   Similarity Score: 33.33%
   Matched Interests: data, python
```

## 9. Key Skills Demonstrated

- Logic building
- Pattern matching
- User input handling
- Recommendation system concept
- Similarity scoring
- Sorting results
- Displaying meaningful output

## 10. Conclusion

This project successfully demonstrates a basic AI recommendation system. It takes user interests, matches them with item attributes, calculates similarity, and recommends relevant learning topics. Although this project does not use a complex machine learning model, it clearly explains the foundation of recommendation systems and how user preferences can be converted into useful suggestions.

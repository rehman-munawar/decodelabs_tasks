# Artificial Intelligence Project 2: Data Classification Using AI

## 1. Introduction

This project is a basic supervised learning classification system. Classification is used when a model needs to predict a category or class. In this project, the model predicts whether a student will `Pass` or `Fail` based on study hours, attendance, and assignment score.

## 2. Objective

The objective of this project is to:

- Load and understand a small dataset.
- Split the dataset into training and testing sets.
- Apply a simple classification algorithm.
- Evaluate the model using accuracy.
- Predict the result for a new student record.

## 3. Dataset

The dataset file is named:

```text
student_performance_dataset.csv
```

It contains the following columns:

| Column | Meaning |
|---|---|
| `study_hours` | Number of hours the student studied |
| `attendance` | Attendance percentage |
| `assignment_score` | Score received in assignment |
| `result` | Final class: Pass or Fail |

## 4. Classification Algorithm

This project uses the K-Nearest Neighbors algorithm.

KNN is a simple classification algorithm. It works by finding the nearest training records to a new record. The most common class among those nearby records becomes the prediction.

In this project:

- `k = 3`
- Distance method = Euclidean distance
- Classes = `Pass` and `Fail`

## 5. Training and Testing

The dataset is divided into two parts:

| Data Part | Purpose |
|---|---|
| Training data | Used by the model to learn patterns |
| Testing data | Used to check model performance |

The project uses:

```text
75% training data
25% testing data
```

## 6. Algorithm Steps

1. Load the CSV dataset.
2. Convert numeric values into features.
3. Split records into training and testing sets.
4. For each test record, calculate distance from training records.
5. Pick the 3 nearest records.
6. Predict the most common class among nearest records.
7. Calculate accuracy.
8. Predict the result for a new student.

## 7. Sample Output

```text
Dataset Summary
---------------
Total records: 20
Pass records: 12
Fail records: 8

Training and Testing Split
--------------------------
Training records: 15
Testing records: 5

Model Result
------------
Algorithm: K-Nearest Neighbors
Accuracy: 100.0%

New Student Prediction
----------------------
Study Hours: 5
Attendance: 82
Assignment Score: 75
Predicted Result: Pass
```

## 8. Key Skills Demonstrated

- Data loading
- Data handling
- Supervised learning basics
- Training and testing split
- K-Nearest Neighbors classification
- Model accuracy calculation
- Prediction on new data

## 9. Conclusion

This project successfully demonstrates a basic data classification model using AI logic. It loads a dataset, splits the data, applies a classification algorithm, checks accuracy, and predicts a result for new input. This gives a clear foundation for understanding supervised machine learning.

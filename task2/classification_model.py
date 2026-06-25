import csv
import math
import random
from collections import Counter


DATASET_FILE = "student_performance_dataset.csv"


def load_dataset(file_path):
    dataset = []

    with open(file_path, mode="r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            features = [
                float(row["study_hours"]),
                float(row["attendance"]),
                float(row["assignment_score"]),
            ]
            label = row["result"]
            dataset.append((features, label))

    return dataset


def split_dataset(dataset, test_ratio=0.25):
    random.seed(7)
    shuffled_data = dataset[:]
    random.shuffle(shuffled_data)

    test_size = int(len(shuffled_data) * test_ratio)
    test_data = shuffled_data[:test_size]
    train_data = shuffled_data[test_size:]

    return train_data, test_data


def euclidean_distance(point_a, point_b):
    total = 0

    for value_a, value_b in zip(point_a, point_b):
        total += (value_a - value_b) ** 2

    return math.sqrt(total)


def predict_knn(train_data, new_student, k=3):
    distances = []

    for features, label in train_data:
        distance = euclidean_distance(features, new_student)
        distances.append((distance, label))

    distances.sort(key=lambda item: item[0])
    nearest_neighbors = distances[:k]
    labels = [label for _, label in nearest_neighbors]

    return Counter(labels).most_common(1)[0][0]


def calculate_accuracy(train_data, test_data):
    correct_predictions = 0

    for features, actual_label in test_data:
        predicted_label = predict_knn(train_data, features)

        if predicted_label == actual_label:
            correct_predictions += 1

    return correct_predictions / len(test_data)


def show_dataset_summary(dataset):
    labels = [label for _, label in dataset]
    label_count = Counter(labels)

    print("Dataset Summary")
    print("---------------")
    print(f"Total records: {len(dataset)}")
    print(f"Pass records: {label_count['Pass']}")
    print(f"Fail records: {label_count['Fail']}")


def main():
    dataset = load_dataset(DATASET_FILE)
    show_dataset_summary(dataset)

    train_data, test_data = split_dataset(dataset)

    print("\nTraining and Testing Split")
    print("--------------------------")
    print(f"Training records: {len(train_data)}")
    print(f"Testing records: {len(test_data)}")

    accuracy = calculate_accuracy(train_data, test_data)

    print("\nModel Result")
    print("------------")
    print("Algorithm: K-Nearest Neighbors")
    print(f"Accuracy: {round(accuracy * 100, 2)}%")

    new_student = [5, 82, 75]
    prediction = predict_knn(train_data, new_student)

    print("\nNew Student Prediction")
    print("----------------------")
    print("Study Hours: 5")
    print("Attendance: 82")
    print("Assignment Score: 75")
    print(f"Predicted Result: {prediction}")


if __name__ == "__main__":
    main()

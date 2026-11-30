from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score
)
from sklearn.model_selection import train_test_split

X = [
    [1, 0],
    [2, 1],
    [3, 1],
    [4, 3],
    [5, 4],
    [6, 5]
]

# X is hours studied and practice tests completed , y is the results

y = [
    "Fail",
    "Fail",
    "Fail",
    "Pass",
    "Pass",
    "Pass"
]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.33,
    random_state=42,
    stratify=y
)

print("X_train:", X_train)
print("X_test:", X_test)
print("y_train:", y_train)
print("y_test:", y_test)

#Actual Classifier
from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", accuracy)
print("Predictions:", predictions)

print("Actual:", y_test)
print("Accuracy:", model.score(X_test, y_test))

cm = confusion_matrix(y_test, predictions)

print("Confusion Matrix:")
print(cm)

precision = precision_score(y_test, predictions, pos_label="Pass", zero_division=0)
recall = recall_score(y_test, predictions, pos_label="Pass", zero_division=0)
f1 = f1_score(y_test, predictions, pos_label="Pass", zero_division=0)

print("Precision:", precision)
print("Recall:", recall)
print("F1-score:", f1)
# Mini-project: Student Pass Prediction
# Goal: Predict whether a student will Pass or Fail.
# Features: Hours studied and practice tests completed.
# Target: Pass or Fail.

new_student = [[3, 2]]
new_student2 = [[5, 4]]
new_student3 = [[1, 5]]

new_prediction = model.predict(new_student)
new_prediction2 = model.predict(new_student2)
new_prediction3 = model.predict(new_student3)

print("New student prediction:", new_prediction)
print("New student 2 prediction:", new_prediction2)
print("New student 3 prediction:", new_prediction3)

print("\n--- Model Evaluation Summary ---")

if accuracy >= 0.8:
    print("The model performed well on the test data.")
else:
    print("The model needs improvement.")

print("Remember: evaluation on a small dataset may not represent future performance.")
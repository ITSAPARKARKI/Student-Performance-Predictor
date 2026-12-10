
import joblib
import pandas as pd

model = joblib.load("student_model.pkl")

while True:
    try:
        study_hours = float(input("Enter study hours (0-24): "))

        if not 0 <= study_hours <= 24:
            print("Invalid! Enter study hours between 0 and 24.")
            continue

        attendance = float(input("Enter attendance (0-100): "))

        if not 0 <= attendance <= 100:
            print("Invalid! Enter attendance between 0 and 100.")
            continue

        break

    except ValueError:
        print("Please enter a valid number. Try again.")

new_student = pd.DataFrame({
    "Study_Hours": [study_hours],
    "Attendance": [attendance]
})

prediction = model.predict(new_student)
probabilities = model.predict_proba(new_student)

print("\nPredicted Result:", prediction[0])

print("\nPrediction Probabilities:")

for result, probability in zip(model.classes_, probabilities[0]):
    print(f"{result}: {probability * 100:.2f}%")

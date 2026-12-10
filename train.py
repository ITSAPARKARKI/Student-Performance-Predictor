import pandas as pd 
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("student.csv")

x = df[["Study_Hours","Attendance"]]
y = df["Result"]

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state= 42
)
model = RandomForestClassifier(n_estimators=100,random_state=42)
model.fit(x,y)
prediction = model.predict(x_test)

print("Accuracy:", accuracy_score(y_test,prediction))
print("Classification Report:")
print(classification_report(y_test,prediction))

joblib.dump(model,"student_model.pkl")
print("\nModel Saved Sucessfully")
import pandas as pd
df = pd.DataFrame(
    {
       "Study_Hours": [
        1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
        2, 3, 4, 6, 7, 8, 9, 5, 1, 10
    ],

    "Attendance": [
        30, 40, 45, 50, 60, 65, 70, 80, 90, 95,
        35, 48, 55, 68, 75, 85, 92, 58, 25, 98
    ],

    "Result": [
        "Fail", "Fail", "Fail", "Fail", "Fail",
        "Pass", "Pass", "Pass", "Pass", "Pass",
        "Fail", "Fail", "Fail", "Pass", "Pass",
        "Pass", "Pass", "Fail", "Fail", "Pass"
    ]
} 
)
df.to_csv("student.csv", index=False)
print("Dataset created successfully!")
print(df.head())
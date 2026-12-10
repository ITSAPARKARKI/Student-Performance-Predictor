# Student-Performance-Predictor
# Student Performance Predictor

A machine learning project that predicts whether a student is likely to pass or fail based on study hours and attendance.

## Features

- Predicts student performance using a Random Forest Classifier.
- Displays prediction probabilities.
- Accepts user input through the terminal.
- Validates user input and handles invalid values.
- Saves and loads the trained machine learning model.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Joblib

## Project Structure

```text
student-performance-predictor/
├── data.py
├── students.csv
├── train.py
├── predict.py
├── student_model.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation


Install the required libraries:

```bash
pip install -r requirements.txt
```

## Usage

First, create the dataset:

```bash
python3 data.py
```

Train and save the model:

```bash
python3 train.py
```

Run the prediction program:

```bash
python3 predict.py
```

Enter study hours and attendance when prompted to receive a prediction.

## Machine Learning Model

This project uses a Random Forest Classifier to predict student results.

The model is trained using study hours and attendance as input features and Pass/Fail as the target.

## Note

This project uses a small sample dataset for educational purposes. Its predictions are demonstrations and should not be used for real academic decisions.

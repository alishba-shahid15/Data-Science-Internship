# Week 4 Capstone — Predicting Applicant Best-Match Outcomes

## Project Description

This project applies a basic machine learning workflow to a cleaned job applicant dataset. The goal is to explore whether selected application-related features and job roles can be used to predict whether an applicant is classified as a Best Match.

## Objective

The objective of this capstone is to combine data cleaning and preparation skills from previous weeks with an introduction to machine learning. The project covers feature preparation, model training, model evaluation, interpretation, and communication of results.

## Dataset

The project uses the cleaned `job_applicants_cleaned.csv` dataset containing 840 applicant records.

The original dataset includes information such as applicant details, job roles, resumes, job descriptions, and a binary `Best Match` outcome.

For this capstone exercise, four additional features were simulated:

- Number of skills listed
- Portfolio availability
- Previous hackathon participation
- Statement quality score

These four features are artificially generated and are not real historical applicant information. A fixed random seed was used so that the simulated data can be reproduced.

## Method

The project followed these main steps:

1. Loaded the cleaned applicant dataset.
2. Added four simulated application-related features.
3. Converted Yes/No variables into numerical values.
4. Converted job-role categories into numerical features.
5. Selected appropriate features and excluded identifiers, demographic variables, and free-text fields from the initial model.
6. Split the dataset into 80% training data and 20% testing data.
7. Trained a Logistic Regression classification model.
8. Evaluated the model using accuracy, precision, recall, and a confusion matrix.
9. Examined which features had the strongest influence on the model's predictions.
10. Documented the model's limitations and possible areas for improvement.

## Key Results

The Logistic Regression model achieved:

- **Accuracy:** 61.90%
- **Precision:** 0.00%
- **Recall:** 0.00%

The confusion matrix showed that the model correctly classified 104 Not Best Match applicants but incorrectly classified all 64 actual Best Match applicants as Not Best Match.

Although the model achieved an accuracy of 61.90%, it was unable to identify any Best Match applicants. This demonstrates why accuracy alone should not be used to judge a classification model.

The feature analysis also showed differences between job-role categories. However, several other features were simulated, so relationships involving those variables should not be interpreted as evidence about real applicant outcomes.

## Limitations

This project has several important limitations.

Four model features were artificially simulated rather than collected from real applications. Therefore, the model cannot establish genuine relationships between those factors and applicant outcomes.

The model also failed to correctly identify the positive Best Match class in the test set.

Historical applicant data may contain existing patterns or biases that a machine learning system could learn and reproduce.

For these reasons, the model is an educational demonstration and should not be used to make real hiring or applicant-selection decisions.

## How to Run the Project

1. Download or clone the project repository.
2. Make sure `job_applicants_cleaned.csv` and the Jupyter notebook are in the same folder.
3. Open the notebook in Jupyter Notebook.
4. Install the required Python libraries if necessary: pandas, NumPy, Matplotlib, and scikit-learn.
5. Run all notebook cells from top to bottom.
6. Review the model evaluation, confusion matrix, feature interpretation, and Executive Summary.

## Technologies Used

- Python
- Jupyter Notebook
- pandas
- NumPy
- Matplotlib
- scikit-learn
- Logistic Regression

##

# Kanban – Diabetes Prediction

**Team:** Soufiane · Mohamed · Abdelouafi

## To do

| # | Task | Who | Wait for |
|---|------|-----|----------|
| 1 | Choose the target: 3 classes (no diabetes / prediabetes / diabetes) or 2 (no / yes) | Everyone | – |
| 2 | Load the data and check it: shape, types, missing values, duplicates | Soufiane | – |
| 3 | Make the charts: target balance, distributions, correlation matrix | Mohamed | 2 |
| 4 | Choose the variables, clean the data, split into train and test | Soufiane | 1, 3 |
| 5 | Train and compare several classifiers with cross-validation | Abdelouafi | 4 |
| 6 | Evaluate: confusion matrix, recall, precision, F1, ROC-AUC | Abdelouafi | 5 |
| 7 | Choose the best model and save it in `models/` | Abdelouafi | 6 |
| 8 | Build the Streamlit app `app.py` (add `streamlit` to `requirements.txt`) | Mohamed | 4 to start, 7 to finish |
| 9 | Test the app with several patient profiles and take screenshots | Soufiane | 8 |
| 10 | Update the README: how to run it, results table | Soufiane | 7 |

## In progress

| # | Task | Who |
|---|------|-----|

## Done

| # | Task | Who |
|---|------|-----|
| – | Create the GitHub repo | Soufiane |
| – | Add the project structure and starter notebook | Soufiane |
| – | Add the dataset (BRFSS 2015) | Soufiane |

## How to use it

1. `git pull` before you start.
2. Move your task's line to **In progress**, then commit and push.
3. When it is finished, move the line to **Done**, then commit and push.
4. One task in progress per person.
5. Only one person edits `notebooks/diabetes.ipynb` at a time: notebooks are hard to merge.

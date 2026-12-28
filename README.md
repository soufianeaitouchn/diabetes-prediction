# Diabetes Prediction

A machine learning project to predict whether a patient has diabetes from medical measurements.

## Team
- Soufiane Ait Ouchn
- Mohamed Nezhari
- Abdelouafi E-raqui

## Project structure
- `data/` – datasets (put the CSV here; `data/raw/` is not committed)
- `notebooks/` – exploration and experiments
- `src/` – reusable code (preprocessing, training, evaluation)
- `models/` – saved models (not committed)

## Setup (Windows)
```powershell
git clone https://github.com/soufianeaitouchn/diabetes-prediction.git
cd diabetes-prediction
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```
Then open `notebooks/diabetes.ipynb` in VS Code and select the `.venv` kernel.

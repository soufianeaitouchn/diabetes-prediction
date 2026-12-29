# Prédiction du diabète

Un projet de machine learning pour prédire si un patient est diabétique à partir de données médicales.

## Équipe
- Soufiane Ait Ouchn
- Mohamed Nezhari
- Abdelouafi E-raqui

## Structure du projet
- `data/` – jeux de données (placer le CSV ici ; `data/raw/` n'est pas versionné)
- `notebooks/` – exploration et expériences
- `src/` – code réutilisable (prétraitement, entraînement, évaluation)
- `models/` – modèles sauvegardés (non versionnés)

## Installation (Windows)
```powershell
git clone https://github.com/soufianeaitouchn/diabetes-prediction.git
cd diabetes-prediction
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```
Ouvrir ensuite `notebooks/diabetes.ipynb` dans VS Code et sélectionner le noyau `.venv`.

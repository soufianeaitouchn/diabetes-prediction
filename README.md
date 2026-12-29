# Prédiction du diabète

Un projet de machine learning pour prédire si une personne est diabétique à partir de ses réponses à un questionnaire de santé (tension, cholestérol, poids, âge...).

## Équipe
- Soufiane Ait Ouchn
- Mohamed Nezhari
- Abdelouafi Er-raqui

## Structure du projet

```
diabetes-prediction/
├── data/diabetes_012_health_indicators_BRFSS2015.csv   # les données
├── notebooks/diabetes.ipynb                            # analyse et entraînement
├── models/best_model.joblib                            # le modèle (pas sur GitHub)
├── app.py                                              # application Streamlit
├── requirements.txt                                    # bibliothèques
└── KANBAN.md                                           # tâches de l'équipe
```

## Installation (Windows)

```powershell
git clone https://github.com/soufianeaitouchn/diabetes-prediction.git
cd diabetes-prediction
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

**Le modèle n'est pas sur GitHub.** Il y a deux façons de l'avoir :
- demander le fichier `best_model.joblib` à l'équipe et le mettre dans `models/` (avec la même version de scikit-learn : 1.10.0) ;
- ou le créer : ouvrir `notebooks/diabetes.ipynb` dans VS Code, choisir le noyau `.venv`, puis cliquer sur **Run All** (quelques minutes).

## Lancer l'application

```powershell
.venv\Scripts\python -m streamlit run app.py
```

Ouvrir ensuite http://localhost:8501, répondre aux questions et cliquer sur **Prédire**. L'application affiche « Risque élevé » ou « Risque faible ».

## Les données

Les données viennent de l'enquête de santé américaine BRFSS 2015 : 253 680 personnes et 22 colonnes.

- **Cible :** 0 = pas de diabète, 1 = diabète. Les 4 631 personnes avec un prédiabète sont supprimées.
- **Nettoyage :** 23 897 doublons supprimés, aucune valeur manquante. Il reste 225 152 personnes, dont 15,6 % de diabétiques.
- **Variables :** 16 gardées sur 21. Les 5 supprimées n'amélioraient pas le résultat.
- **Découpage :** 80 % pour l'entraînement, 20 % pour le test.
- **Équilibrage :** l'entraînement contient autant de diabétiques que de non-diabétiques. Le test garde les vraies proportions.

## Résultats

Résultats sur les 45 031 personnes du test :

| Modèle | ROC-AUC | Rappel | Précision | F1 |
|---|---|---|---|---|
| **Forêt aléatoire** | **0,818** | **0,775** | **0,327** | **0,460** |
| Régression logistique | 0,814 | 0,758 | 0,334 | 0,464 |
| KNN | 0,810 | 0,789 | 0,315 | 0,450 |
| SVM | 0,806 | 0,790 | 0,321 | 0,457 |
| Arbre de décision | 0,805 | 0,750 | 0,322 | 0,450 |

Le modèle choisi est la **forêt aléatoire** : elle a le meilleur ROC-AUC, un bon rappel et elle est rapide. Les 5 modèles sont très proches.

- **Rappel de 0,775 :** le modèle trouve environ 78 % des diabétiques.
- **Précision de 0,327 :** quand il dit « risque élevé », la personne est vraiment diabétique environ 1 fois sur 3.

## Limites

- Le modèle manque environ 22 % des diabétiques et donne beaucoup de fausses alertes.
- Il n'a pas appris avec des personnes prédiabétiques : il est moins fiable pour elles.
- Les données viennent des États-Unis en 2015 : les résultats peuvent être différents dans un autre pays.
- Son score n'est pas une vraie probabilité, donc l'application ne l'affiche pas.

**Ce projet est un travail d'étudiants. Il ne remplace pas l'avis d'un médecin.**

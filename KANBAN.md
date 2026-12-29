# Kanban – Prédiction du diabète

**Équipe :** Soufiane · Mohamed · Abdelouafi

## À faire

| N° | Tâche | Qui | Après |
|---|------|-----|----------|
| 4 | Choisir les variables, nettoyer les données, séparer en entraînement et test | Soufiane | 3 |
| 5 | Entraîner et comparer plusieurs classifieurs avec la validation croisée | Abdelouafi | 4 |
| 6 | Évaluer : matrice de confusion, rappel, précision, F1, ROC-AUC | Abdelouafi | 5 |
| 7 | Choisir le meilleur modèle et le sauvegarder dans `models/` | Abdelouafi | 6 |
| 8 | Créer l'application Streamlit `app.py` (ajouter `streamlit` à `requirements.txt`) | Mohamed | 4 pour commencer, 7 pour finir |
| 9 | Tester l'application avec plusieurs profils de patients et faire des captures d'écran | Soufiane | 8 |
| 10 | Mettre à jour le README : comment lancer le projet, tableau des résultats | Soufiane | 7 |

## En cours

| N° | Tâche | Qui |
|---|------|-----|

## Terminé

| N° | Tâche | Qui |
|---|------|-----|
| – | Créer le dépôt GitHub | Soufiane |
| – | Ajouter la structure du projet et le notebook de départ | Soufiane |
| – | Ajouter le jeu de données (BRFSS 2015) | Soufiane |
| 1 | Choisir la cible : 2 classes, 0 = pas de diabète, 1 = diabète (lignes de prédiabète supprimées) | Tous |
| 2 | Charger et vérifier les données : dimensions, types, valeurs manquantes, doublons | Soufiane |
| 3 | Faire les graphiques : équilibre de la cible, distributions, matrice de corrélation | Mohamed |

## Comment l'utiliser

1. Faire `git pull` avant de commencer.
2. Déplacer la ligne de votre tâche dans **En cours**, puis commit et push.
3. Quand elle est finie, déplacer la ligne dans **Terminé**, puis commit et push.
4. Une seule tâche en cours par personne.
5. Une seule personne modifie `notebooks/diabetes.ipynb` à la fois : les notebooks sont difficiles à fusionner.

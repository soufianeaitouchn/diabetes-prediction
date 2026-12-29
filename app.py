import streamlit as st
import pandas as pd
import joblib

# 1. Charger le modèle (la forêt aléatoire)
model = joblib.load("models/best_model.joblib")

st.title("Prédiction du diabète")
st.write("Répondez aux questions, puis cliquez sur le bouton.")

# 2. Les choix des listes
# L'ordre est important : 1er choix = 1, 2e choix = 2, etc. (comme dans les données)
ages = ["18-24 ans", "25-29 ans", "30-34 ans", "35-39 ans", "40-44 ans",
        "45-49 ans", "50-54 ans", "55-59 ans", "60-64 ans", "65-69 ans",
        "70-74 ans", "75-79 ans", "80 ans ou plus"]

santes = ["Excellente", "Très bonne", "Bonne", "Moyenne", "Mauvaise"]

etudes = ["Aucune", "Primaire / collège", "Lycée sans diplôme",
          "Diplôme du lycée (bac)", "Université (1 à 3 ans)", "Université (4 ans ou plus)"]

revenus = ["Moins de 10 000 $", "10 000 à 15 000 $", "15 000 à 20 000 $", "20 000 à 25 000 $",
           "25 000 à 35 000 $", "35 000 à 50 000 $", "50 000 à 75 000 $", "75 000 $ ou plus"]

# 3. Les questions
st.header("Vous")
sexe = st.selectbox("Sexe", ["Femme", "Homme"])
age = st.selectbox("Âge", ages)
poids = st.number_input("Poids (kg)", 30, 250, 70)
taille = st.number_input("Taille (cm)", 120, 220, 170)
etude = st.selectbox("Niveau d'études", etudes)
revenu = st.selectbox("Revenu du foyer par an", revenus)

st.header("Votre santé")
sante = st.selectbox("Votre santé en général", santes)
jours_mental = st.slider("Jours de mauvaise santé mentale (30 derniers jours)", 0, 30, 0)
jours_physique = st.slider("Jours de mauvaise santé physique (30 derniers jours)", 0, 30, 0)

# Case cochée = oui (1), case vide = non (0)
st.header("Cochez si c'est oui")
tension = st.checkbox("Hypertension (tension élevée)")
cholesterol = st.checkbox("Cholestérol élevé")
test_cholesterol = st.checkbox("Test de cholestérol dans les 5 dernières années")
avc = st.checkbox("Déjà eu un AVC")
coeur = st.checkbox("Maladie du cœur ou crise cardiaque")
marche = st.checkbox("Difficulté à marcher ou à monter les escaliers")
sport = st.checkbox("Activité physique dans les 30 derniers jours")
alcool = st.checkbox("Beaucoup d'alcool (par semaine : homme plus de 14 verres, femme plus de 7)")

# 4. La prédiction
if st.button("Prédire"):

    # BMI = poids (kg) / taille (m) au carré
    bmi = round(poids / (taille / 100) ** 2)

    # Les 16 variables, avec les mêmes noms et le même ordre que dans le notebook
    # index() donne la position (0, 1, 2...), donc on ajoute 1
    patient = pd.DataFrame([{
        "HighBP": int(tension),
        "HighChol": int(cholesterol),
        "CholCheck": int(test_cholesterol),
        "BMI": bmi,
        "Stroke": int(avc),
        "HeartDiseaseorAttack": int(coeur),
        "PhysActivity": int(sport),
        "HvyAlcoholConsump": int(alcool),
        "GenHlth": santes.index(sante) + 1,
        "MentHlth": jours_mental,
        "PhysHlth": jours_physique,
        "DiffWalk": int(marche),
        "Sex": int(sexe == "Homme"),
        "Age": ages.index(age) + 1,
        "Education": etudes.index(etude) + 1,
        "Income": revenus.index(revenu) + 1,
    }])

    # Le modèle répond 0 (pas de diabète) ou 1 (diabète)
    prediction = model.predict(patient)[0]

    st.write("Votre BMI :", bmi)
    if prediction == 1:
        st.error("Risque élevé de diabète")
    else:
        st.success("Risque faible de diabète")

    st.info("Ce résultat ne remplace pas l'avis d'un médecin.")

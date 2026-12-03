from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

from notebooks.pretraitement_lep import imputer_par_statut

RACINE = Path(__file__).resolve().parent
DONNEES = RACINE / "data" / "processed"
MORTALITE_AVANT_CINQ_ANS = "under_five_mortality_per_1000_live_births"

LIBELLES = {
    "status": "Statut de développement",
    "adult_mortality": "Mortalité adulte (pour 1 000)",
    MORTALITE_AVANT_CINQ_ANS: "Mortalité avant cinq ans (pour 1 000 naissances vivantes)",
    "infant_mortality_per_1000_live_births": "Mortalité infantile (pour 1 000 naissances vivantes)",
    "health_expenditure_pc_usd": "Dépenses de santé par habitant (USD)",
    "gni_per_capita_ppp_2021": "RNB par habitant (PPA de 2021)",
    "expected_years_of_schooling": "Années de scolarisation attendues",
    "gdp": "PIB par habitant (USD)",
    "population": "Population",
}


@st.cache_resource
def charger_modele():
    return joblib.load(RACINE / "models" / "lep22_foret_aleatoire.joblib")


@st.cache_data
def lire_csv(chemin, version_fichier):
    return pd.read_csv(chemin, encoding="utf-8-sig")


def libelle(variable):
    return LIBELLES.get(variable, variable.replace("_", " "))


def afficher_annees(valeur, signee=False):
    texte = f"{valeur:+.2f}" if signee else f"{valeur:.2f}"
    return f"{texte.replace('.', ',')} ans"


st.set_page_config(page_title="Espérance de vie", layout="centered")
st.title("Estimer l’espérance de vie")

modele = charger_modele()
variables = modele.feature_names_in_.tolist()
numeriques = [variable for variable in variables if variable != "status"]

fichier_historique = DONNEES / "life_expectancy_modelisation.csv"
historique = lire_csv(fichier_historique, fichier_historique.stat().st_mtime_ns)
reference = historique.loc[
    historique["ensemble"].isin(["entrainement", "validation"]), variables
]

# Choisir le jeu de données correspondant à l'année.
annee = st.selectbox("Année", [2015, 2014, 2016])

if annee == 2016:
    fichier_2016 = DONNEES / "life_expectancy_demo_2016.csv"
    if not fichier_2016.is_file():
        st.info("Exécute la cellule d’export de demo_2016.ipynb pour activer 2016.")
        st.stop()

    observations = lire_csv(fichier_2016, fichier_2016.stat().st_mtime_ns)
    colonne_observee = "valeur_observee_2016"
    st.caption("Démonstration 2016 · Canada et Afrique du Sud")
else:
    observations = historique.loc[
        historique["ensemble"].eq("test") & historique["year"].eq(annee)
    ]
    colonne_observee = "life_expectancy"

pays = observations.set_index("iso3").sort_values("country")
codes = pays.index.tolist()

if not codes:
    st.info("Aucun pays disponible pour cette année.")
    st.stop()

iso3 = st.selectbox(
    "Pays",
    codes,
    index=codes.index("DZA") if "DZA" in codes else 0,
    format_func=lambda code: pays.at[code, "country"],
    key=f"pays_{annee}",
)

# Garder l'ordre attendu par la forêt et imputer à partir de 2000–2013.
observation = pays.loc[[iso3]]
entrees = observation.reindex(columns=variables)
manquantes = entrees.isna().iloc[0]
entrees_imputees = imputer_par_statut(reference, entrees, numeriques)

if entrees_imputees.isna().any().any():
    st.error("Certaines entrées du modèle sont encore manquantes.")
    st.stop()

st.caption(f"{manquantes.sum()} entrées imputées sur {len(variables)}")

with st.expander("Voir les indicateurs utilisés"):
    indicateurs = pd.DataFrame({
        "Indicateur": [libelle(variable) for variable in variables],
        "Valeur utilisée": entrees_imputees.iloc[0].astype(str).tolist(),
        "Imputée": manquantes.map({True: "Oui", False: "Non"}).tolist(),
    })
    st.dataframe(indicateurs, hide_index=True)

# Mémoriser l'estimation pendant les interactions avec les widgets.
cle = f"{iso3}_{annee}"
cle_estimation = f"estimation_{cle}"

if st.button("Estimer", type="primary", key=f"estimer_{cle}"):
    st.session_state[cle_estimation] = float(modele.predict(entrees_imputees)[0])

if cle_estimation not in st.session_state:
    st.stop()

estimation = st.session_state[cle_estimation]
st.metric("Espérance de vie estimée", afficher_annees(estimation))

reveler = annee != 2016 or st.checkbox(
    "Révéler la valeur observée de 2016", key=f"reveler_{cle}"
)

if reveler:
    observee = observation[colonne_observee].iloc[0]
    if pd.notna(observee):
        gauche, droite = st.columns(2)
        gauche.metric("Valeur observée", afficher_annees(observee))
        droite.metric("Estimation − observation", afficher_annees(estimation - observee, True))
    else:
        st.info("La valeur observée est indisponible pour ce pays.")

# Modifier une seule entrée et comparer les deux prédictions.
st.subheader("Tester un scénario")

variable = st.selectbox(
    "Indicateur à modifier",
    numeriques,
    index=numeriques.index(MORTALITE_AVANT_CINQ_ANS),
    format_func=libelle,
    key=f"variable_{cle}",
)
cle_scenario = f"scenario_{cle}_{variable}"

with st.form(cle_scenario):
    valeur = st.number_input(
        "Valeur du scénario",
        value=float(entrees_imputees[variable].iloc[0]),
        format="%.4f",
    )
    soumettre = st.form_submit_button("Estimer le scénario")

if soumettre:
    scenario = entrees_imputees.copy()
    scenario[variable] = valeur
    st.session_state[f"resultat_{cle_scenario}"] = (
        valeur,
        float(modele.predict(scenario)[0]),
    )

resultat = st.session_state.get(f"resultat_{cle_scenario}")
if resultat is not None:
    valeur_testee, estimation_scenario = resultat
    st.write(f"**{libelle(variable)}** · Valeur testée : {valeur_testee:g}")
    initiale, modifiee, difference = st.columns(3)
    initiale.metric("Estimation initiale", afficher_annees(estimation))
    modifiee.metric("Estimation du scénario", afficher_annees(estimation_scenario))
    difference.metric("Différence", afficher_annees(estimation_scenario - estimation, True))
    st.caption("Cette différence mesure la réaction du modèle au scénario.")
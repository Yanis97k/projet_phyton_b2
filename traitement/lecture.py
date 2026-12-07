import pandas as pd
COLONNES_OBLIGATOIRES = [
    "technicien", "adresse", "ville", "code_postal",
    "type", "duree_minutes", "date",
]
COLONNES_NUMERIQUES = ["duree_minutes"]
MOTIF_ADRESSE = r"\d+\s*"
MOTIF_CODE_POSTAL = r"\d{5}\S.*"
def charger_csv(chemin):
    return pd.read_csv(chemin, dtype={"code_postal": str}, keep_default_na=False)

import pandas as pd
import matplotlib.pyplot as plt

# Charger le fichier CSV
df = pd.read_csv("ventes.csv")

# Aperçu des 5 premières lignes
print(df.head())
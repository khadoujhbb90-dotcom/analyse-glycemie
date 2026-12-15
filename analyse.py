
import pandas as pd
import matplotlib.pyplot as plt

# Lire les données
df = pd.read_csv("donnees_glycemie.csv")

# Afficher les données
print("Données des patients :")
print(df)

# Calculer les statistiques
moyenne = df["Glycemie_mg_dL"].mean()
minimum = df["Glycemie_mg_dL"].min()
maximum = df["Glycemie_mg_dL"].max()

print("\nRésultats de l'analyse :")
print("Glycémie moyenne :", moyenne, "mg/dL")
print("Glycémie minimale :", minimum, "mg/dL")
print("Glycémie maximale :", maximum, "mg/dL")

# Graphique 1 : glycémie de chaque patient
plt.figure(figsize=(8, 5))
plt.bar(df["Patient"], df["Glycemie_mg_dL"])
plt.title("Glycémie de chaque patient")
plt.xlabel("Patients")
plt.ylabel("Glycémie (mg/dL)")
plt.savefig("graphique_glycemie.png")
plt.show()

# Graphique 2 : distribution des valeurs
plt.figure(figsize=(8, 5))
plt.hist(df["Glycemie_mg_dL"], bins=5, edgecolor="black")
plt.title("Distribution des valeurs de glycémie")
plt.xlabel("Glycémie (mg/dL)")
plt.ylabel("Nombre de patients")
plt.savefig("distribution_glycemie.png")
plt.show()

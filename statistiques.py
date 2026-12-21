# statistiques.py
# Bonus semaine 4
# Responsable : Bastien Fleury

from datetime import datetime
from test_fichier_log import MOTIFS
import math


def extraire_timestamp(ligne):
    debut = ligne[:19]

    try:
        return datetime.strptime(debut, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None


def repartition_horaire(lignes):
    repartition = {}

    for ligne in lignes:
        if not any(motif in ligne for motif in MOTIFS):
            continue

        timestamp = extraire_timestamp(ligne)

        if timestamp is None:
            continue

        heure = timestamp.hour
        repartition[heure] = repartition.get(heure, 0) + 1

    return repartition


def intervalles_pour_motif(lignes, motif):
    timestamps = []

    for ligne in lignes:
        if motif in ligne:
            timestamp = extraire_timestamp(ligne)

            if timestamp is not None:
                timestamps.append(timestamp)

    timestamps.sort()

    intervalles = []

    for i in range(1, len(timestamps)):
        intervalle = (
            timestamps[i] - timestamps[i - 1]
        ).total_seconds()

        intervalles.append(intervalle)

    return intervalles


def moyenne(valeurs):
    if len(valeurs) == 0:
        return 0.0

    return sum(valeurs) / len(valeurs)


def ecart_type(valeurs):
    if len(valeurs) < 2:
        return 0.0

    moy = moyenne(valeurs)

    variance = sum((x - moy) ** 2 for x in valeurs) / len(valeurs)

    return math.sqrt(variance)


def heure_de_pointe(repartition):
    if not repartition:
        return None

    return min(
        repartition,
        key=lambda heure: (-repartition[heure], heure)
    )


def ecrire_statistiques(lignes, chemin_sortie="statistiques.txt"):

    repartition = repartition_horaire(lignes)

    with open(chemin_sortie, "w", encoding="utf-8") as fichier:

        fichier.write("===== STATISTIQUES SENTINEL =====\n\n")

        fichier.write("REPARTITION PAR HEURE\n")

        for heure in sorted(repartition):
            fichier.write(
                f"{heure:02d}h : {repartition[heure]} incident(s)\n"
            )

        pointe = heure_de_pointe(repartition)

        fichier.write("\nHEURE DE POINTE\n")

        if pointe is None:
            fichier.write("Aucun incident enregistré.\n")
        else:
            fichier.write(
                f"Heure de pointe : {pointe:02d}h "
                f"({repartition[pointe]} incident(s))\n"
            )

        fichier.write("\nINTERVALLES ENTRE INCIDENTS\n")

        for motif in MOTIFS:
            intervalles = intervalles_pour_motif(lignes, motif)

            fichier.write(f"\nMotif : {motif}\n")
            fichier.write(f"Nombre d'intervalles : {len(intervalles)}\n")
            fichier.write(f"Moyenne : {moyenne(intervalles):.2f} secondes\n")
            fichier.write(f"Ecart-type : {ecart_type(intervalles):.2f} secondes\n")


if __name__ == "__main__":

    try:
        with open("evenements.log", "r", encoding="utf-8") as fichier:
            lignes = fichier.readlines()

    except FileNotFoundError:
        lignes = []

    ecrire_statistiques(lignes)

    print("Statistiques écrites dans statistiques.txt")
# statistiques.py
# Bonus semaine 4 — Responsable : [Prénom Nom]
# Rôle : calculer des statistiques avancées sur les incidents d'un log.

from datetime import datetime
from test_fichier_log import MOTIFS
with open("exemple.log", "w", encoding="utf-8") as fichier:

def extraire_timestamp(ligne):






    """
    Extrait la date/heure d'une ligne de log.
    Renvoie un objet datetime, ou None si la ligne ne commence pas par un timestamp.

    Format attendu en début de ligne : "2026-11-04 12:05:10"
    Indice : les 19 premiers caractères de la ligne.
    """
    # À COMPLÉTER
    # 1. Prendre ligne[:19]
    # 2. Essayer datetime.strptime(debut, "%Y-%m-%d %H:%M:%S")
    # 3. En cas d'erreur (ValueError), renvoyer None
    pass


def repartition_horaire(lignes):
    """
    Renvoie un dictionnaire {heure: nombre_incidents} où heure est un entier 0-23.
    Ne compter que les lignes qui contiennent au moins un motif de MOTIFS.
    """
    # À COMPLÉTER
    # Pour chaque ligne :
    #   - si aucun motif de MOTIFS n'est dans la ligne, passer
    #   - extraire le timestamp
    #   - si timestamp est None, passer
    #   - incrémenter repartition[timestamp.hour]
    pass


def intervalles_pour_motif(lignes, motif):
    """
    Renvoie la liste des intervalles (en secondes) entre deux occurrences
    consécutives du motif donné.
    Exemple : si le motif apparaît à 10:00:00, 10:00:30 et 10:01:00,
    la liste renvoyée est [30.0, 30.0].
    """
    # À COMPLÉTER
    # 1. Construire la liste des timestamps des lignes contenant motif
    # 2. Trier cette liste (au cas où)
    # 3. Pour i de 1 à len(timestamps)-1 :
    #       intervalle = (timestamps[i] - timestamps[i-1]).total_seconds()
    #       ajouter à la liste
    pass


def moyenne(valeurs):
    """Moyenne arithmétique. Renvoie 0.0 si la liste est vide."""
    # À COMPLÉTER
    pass


def ecart_type(valeurs):
    """
    Écart-type (population). Renvoie 0.0 si la liste a moins de 2 éléments.
    Formule : sqrt( sum((x - moyenne)**2) / N )
    Indice : import math, math.sqrt(...)
    """
    # À COMPLÉTER
    pass


def heure_de_pointe(repartition):
    """
    Renvoie l'heure (int) avec le plus d'incidents, ou None si la répartition est vide.
    En cas d'égalité, renvoyer la plus petite heure.
    """
    # À COMPLÉTER
    pass


def ecrire_statistiques(lignes, chemin_sortie="statistiques.txt"):
    """
    Écrit un rapport statistique dans le fichier de sortie.
    Format attendu : voir l'exemple ci-dessous.
    """
    # À COMPLÉTER
    # Utiliser repartition_horaire, intervalles_pour_motif, moyenne, ecart_type,
    # heure_de_pointe, puis écrire dans le fichier.
    pass
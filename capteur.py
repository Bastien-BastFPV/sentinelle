# capteur.py
# Lit les nouvelles lignes de evenements_site.log et les renvoie
# sous forme d'événements structurés.
# FOURNI AUX ÉLÈVES — NE PAS MODIFIER.

import os
from datetime import datetime

FICHIER_SITE = "evenements_site.log"
FICHIER_POSITION = ".capteur_position"


def _lire_position():
    """Renvoie le nombre de lignes déjà lues lors de l'appel précédent."""
    if not os.path.exists(FICHIER_POSITION):
        return 0
    with open(FICHIER_POSITION, "r", encoding="utf-8") as f:
        return int(f.read().strip() or "0")


def _ecrire_position(n):
    with open(FICHIER_POSITION, "w", encoding="utf-8") as f:
        f.write(str(n))


def capter_nouveaux_evenements():
    """
    Renvoie la liste des nouveaux événements depuis le dernier appel.
    Chaque événement est un dictionnaire :
        {
            "timestamp": "2026-11-04 15:42:20",
            "type": "LOGIN_SUCCESS",
            "utilisateur": "alice",
            "ligne_brute": "2026-11-04 15:42:20 SITE LOGIN_SUCCESS user=alice"
        }
    Met à jour la position pour ne pas relire les mêmes lignes.
    """
    if not os.path.exists(FICHIER_SITE):
        return []

    with open(FICHIER_SITE, "r", encoding="utf-8") as f:
        toutes_lignes = f.readlines()

    deja_lu = _lire_position()
    nouvelles = toutes_lignes[deja_lu:]
    _ecrire_position(len(toutes_lignes))

    evenements = []
    for ligne in nouvelles:
        ligne = ligne.strip()
        if not ligne:
            continue
        # Format : "YYYY-MM-DD HH:MM:SS SITE TYPE user=XXX"
        morceaux = ligne.split()
        if len(morceaux) < 5:
            continue
        timestamp = f"{morceaux[0]} {morceaux[1]}"
        type_evt = morceaux[3]
        utilisateur = morceaux[4].replace("user=", "")
        evenements.append({
            "timestamp": timestamp,
            "type": type_evt,
            "utilisateur": utilisateur,
            "ligne_brute": ligne,
        })
    return evenements


def reinitialiser_capteur():
    """Supprime la position mémorisée (utile pour les tests)."""
    if os.path.exists(FICHIER_POSITION):
        os.remove(FICHIER_POSITION)
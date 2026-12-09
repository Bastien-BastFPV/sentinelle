import sys
import test_fichier_log
import detection
import rapport


def main():
    # 1. Vérifier les arguments
    if len(sys.argv) < 2:
        print("Usage : python sentinel.py <fichier.log>")
        return

    # 2. Récupérer le chemin
    chemin = sys.argv[1]

    # 3. Lire les lignes
    lignes = test_fichier_log.test_fichier_log(chemin)

    # 4. Vérifier si des lignes ont été lues
    if not lignes:
        print("Aucune ligne lue. Arrêt.")
        return

    # 5. Détecter
    resultats = detection.detection(lignes)

    # 6. Écrire le rapport
    rapport.rapport(resultats)
if __name__ == "__main__":
    main()
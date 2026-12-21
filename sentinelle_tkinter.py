import tkinter as tk
from tkinter import ttk
from tkinter import ttk
import subprocess
import sys
from pathlib import Path
from capteur import capter_nouveaux_evenements


# Dossier où se trouvent les fichiers Python
DOSSIER = Path(__file__).resolve().parent


class Interface:

    def __init__(self, root):
        self.root = root
        self.root.title("Sentinel - Monitoring graphique")
        self.root.geometry("900x600")

        # Création du Notebook
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True)

        # 1. Créer les cadres
        frame_rapport = ttk.Frame(self.notebook)
        frame_stats = ttk.Frame(self.notebook)
        frame_live = ttk.Frame(self.notebook)
        frame_graphique = ttk.Frame(self.notebook)

        # 2. Ajouter les onglets
        self.notebook.add(frame_rapport, text="Rapport")
        self.notebook.add(frame_stats, text="Statistiques")
        self.notebook.add(frame_live, text="Live")
        self.notebook.add(frame_graphique, text="Graphique")

        # Zone Rapport
        self.txt_rapport = tk.Text(
            frame_rapport, font=("Courier", 11)
        )
        self.txt_rapport.pack(fill="both", expand=True)

        # Zone Statistiques
        self.txt_stats = tk.Text(
            frame_stats, font=("Courier", 11)
        )
        self.txt_stats.pack(fill="both", expand=True)

        # Zone Live
        self.zone_live = tk.Text(
            frame_live, font=("Courier", 11)
        )
        self.zone_live.pack(fill="both", expand=True)

        # Zone Graphique
        self.canvas = tk.Canvas(
            frame_graphique,
            bg="white"
        )
        self.canvas.pack(fill="both", expand=True)

        # Détecter les changements d'onglet
        self.notebook.bind(
            "<<NotebookTabChanged>>",
            self.changer_onglet
        )

        # Lancement du rafraîchissement Live
        self.rafraichir_live()

    # Fonction pour détecter l'onglet sélectionné
    def changer_onglet(self, event):

        onglet = self.notebook.tab("current")["text"]

        if onglet == "Rapport":
            self.afficher_rapport()

        elif onglet == "Statistiques":
            self.afficher_statistiques()

    # Fonction pour afficher le rapport
    def afficher_rapport(self):

        self.txt_rapport.delete("1.0", "end")

        try:
            subprocess.run(
                [sys.executable, str(DOSSIER / "rapport.py")],
                cwd=DOSSIER,
                check=True,
                capture_output=True,
                text=True
            )

            with open(
                DOSSIER / "rapport.txt",
                "r",
                encoding="utf-8"
            ) as fichier:
                contenu = fichier.read()

            self.txt_rapport.insert("1.0", contenu)

        except Exception as erreur:
            self.txt_rapport.insert(
                "1.0",
                f"Erreur lors de la génération du rapport :\n{erreur}"
            )

    # Fonction pour afficher les statistiques
    def afficher_statistiques(self):

        self.txt_stats.delete("1.0", "end")

        try:
            subprocess.run(
                [sys.executable, str(DOSSIER / "statistiques.py")],
                cwd=DOSSIER,
                check=True,
                capture_output=True,
                text=True
            )

            with open(
                DOSSIER / "statistiques.txt",
                "r",
                encoding="utf-8"
            ) as fichier:
                contenu = fichier.read()

            self.txt_stats.insert("1.0", contenu)

        except Exception as erreur:
            self.txt_stats.insert(
                "1.0",
                f"Erreur lors du calcul des statistiques :\n{erreur}"
            )

    # Fonction de rafraîchissement Live
    def rafraichir_live(self):

        evenements = capter_nouveaux_evenements()

        if evenements:
            for evenement in evenements:

                texte = (
                    evenement["timestamp"] + " | "
                    + evenement["type"] + " | "
                    + evenement["utilisateur"]
                )

                self.zone_live.insert("end", texte + "\n")

            self.zone_live.see("end")

        # Rappeler la fonction dans 2 secondes
        self.root.after(2000, self.rafraichir_live)


# Lancement de l'application
root = tk.Tk()
app = Interface(root)
root.mainloop()
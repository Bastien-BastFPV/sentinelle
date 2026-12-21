# site_web.py
# Site web pédagogique avec login et journalisation des événements.


from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from datetime import datetime
import html

UTILISATEURS = {
    "alice": "motdepasse1",
    "bob": "motdepasse2",
}

FICHIER_EVENEMENTS = "evenements_site.log"
PORT = 8000


def journaliser(action, utilisateur="anonyme"):
    moment = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ligne = f"{moment} SITE {action} user={utilisateur}\n"
    with open(FICHIER_EVENEMENTS, "a", encoding="utf-8") as f:
        f.write(ligne)


class MonServeur(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            self.page_accueil()
            journaliser("ACCUEIL_VU")
        elif self.path == "/login":
            self.page_login()
            journaliser("LOGIN_PAGE_VUE")
        elif self.path == "/connecte":
            self.page_connecte()
            journaliser("PAGE_CONNECTEE_VUE")
        else:
            self.send_error(404, "Page non trouvée")
            journaliser("ERREUR_404")

    def do_POST(self):
        if self.path == "/login":
            longueur = int(self.headers.get("Content-Length", 0))
            corps = self.rfile.read(longueur).decode("utf-8")
            params = parse_qs(corps)
            utilisateur = params.get("user", [""])[0]
            mot_de_passe = params.get("pass", [""])[0]

            if UTILISATEURS.get(utilisateur) == mot_de_passe:
                self.send_response(302)
                self.send_header("Location", "/connecte")
                self.end_headers()
                journaliser("LOGIN_SUCCESS", utilisateur)
            else:
                self.page_login(erreur="Identifiants incorrects.")
                journaliser("LOGIN_FAILED", utilisateur or "inconnu")

    def envoyer_page(self, titre, contenu):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        page = f"""<!DOCTYPE html>
<html lang="fr">
<head><meta charset="utf-8"><title>Sentinel - {titre}</title></head>
<body style="font-family: sans-serif; margin: 40px;">
<h1 style="color:darkblue">{titre}</h1>{contenu}
</body></html>"""
        self.wfile.write(page.encode("utf-8"))

    def page_accueil(self):
        self.envoyer_page("Accueil",
            '<p>Bienvenue sur le site de démonstration pour <strong>Sentinel</strong>.</p>'
            '<p>Ce site a pour but de monitorer des événement via l\'application Sentinel</p>'
            '<p><a href="/login">Se connecter</a></p>')

    def page_login(self, erreur=None):
        msg = f'<p style="color:red">{html.escape(erreur)}</p>' if erreur else ""
        contenu = f"""{msg}
<form method="POST" action="/login">
<label>Utilisateur : <input name="user"></label><br><br>
<label>Mot de passe : <input name="pass" type="password"></label><br><br>
<button type="submit">Se connecter</button>
</form>
<p>Utilisateurs de test : alice / motdepasse1, bob / motdepasse2</p>"""
        self.envoyer_page("Connexion", contenu)

    def page_connecte(self):
        self.envoyer_page("Espace connecté",
            '<p>Tu es connecté.</p>'
            '<p><a href="/login">Se déconnecter</a></p>')


if __name__ == "__main__":
    print(f"Site démarré sur http://localhost:{PORT}")
    print(f"Les événements sont écrits dans {FICHIER_EVENEMENTS}")
    HTTPServer(("localhost", PORT), MonServeur).serve_forever()
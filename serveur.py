# Importe la fonction partial qui permet de préremplir certains paramètres
# d'une fonction avant son exécution
from functools import partial

# Importe le gestionnaire HTTP simple et la fonction test qui lance un serveur web
from http.server import SimpleHTTPRequestHandler, test


# ------------------------------------------------------
# Forcer l'encodage UTF-8 pour tous les types de fichiers
# ------------------------------------------------------

# Parcourt tous les types MIME connus du serveur HTTP
# et ajoute "charset=UTF-8" à chacun d'eux
SimpleHTTPRequestHandler.extensions_map = {
    k: v + ';charset=UTF-8'
    for k, v in SimpleHTTPRequestHandler.extensions_map.items()
}


# ------------------------------------------------------
# Forcer explicitement l'UTF-8 pour les fichiers .txt
# ------------------------------------------------------

# Associe les fichiers .txt au type texte avec encodage UTF-8
SimpleHTTPRequestHandler.extensions_map['.txt'] = 'text/plain; charset=utf-8'


# ------------------------------------------------------
# Lancement du serveur web
# ------------------------------------------------------

# Démarre un serveur HTTP sur le port 8000
# directory='.' signifie que le serveur partage le dossier courant
# Exemple d'accès : http://localhost:8000
test(
    HandlerClass=partial(
        SimpleHTTPRequestHandler,
        directory='.'
    ),
    port=8000
)
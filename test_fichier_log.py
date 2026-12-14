fichier = "exemple.log"
num_ligne = 0
nb_error = 0
nb_failed = 0
nb_timeout = 0
nb_warning = 0
nb_info = 0
MOTIFS = ["ERROR", "Failed password", "timeout", "warn", "info"]
#verifier les erreurs:
def error_test(ligne, num_ligne):
    global nb_error, nb_failed, nb_timeout, nb_warning, nb_info
    if MOTIFS[0].lower() in ligne.lower():
        nb_error += 1
        print(f"l.{num_ligne}: {ligne}")

#verifier les failed:
def failed_test(ligne, num_ligne):
    global nb_error, nb_failed, nb_timeout, nb_warning, nb_info
    if MOTIFS[1].lower() in ligne.lower():
        nb_failed += 1
        print(f"l.{num_ligne}: {ligne}")

#verifier les timeout:
def timeout_test(ligne, num_ligne):
    global nb_error, nb_failed, nb_timeout, nb_warning, nb_info
    if MOTIFS[2].lower() in ligne.lower():
        nb_timeout += 1
        print(f"l.{num_ligne}: {ligne}")

#verifier les warn:
def warn_test(ligne, num_ligne):
    global nb_error, nb_failed, nb_timeout, nb_warning, nb_info
    if MOTIFS[3].lower() in ligne.lower():
        nb_warning += 1
        print(f"l.{num_ligne}: {ligne}")

#verifier les info:
def info_test(ligne, num_ligne):
    global nb_error, nb_failed, nb_timeout, nb_warning, nb_info
    if MOTIFS[4].lower() in ligne.lower():
        nb_info += 1
        print(f"l.{num_ligne}: {ligne}")

with open(fichier, "r", encoding="utf-8") as fichier:
    for ligne in fichier:
        num_ligne += 1
        error_test(ligne, num_ligne)
        failed_test(ligne, num_ligne)
        timeout_test(ligne, num_ligne)
        warn_test(ligne, num_ligne)
        info_test(ligne, num_ligne)
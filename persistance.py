import json
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent
FICHIER_UTILISATEUR = DOSSIER / 'utilisateur.json'
FICHIER_DEPENSES = DOSSIER / 'depenses.json'


def sauvegarder(fichier, donnees):
    temporaire = fichier.with_suffix('.tmp')
    temporaire.write_text(json.dumps(donnees, ensure_ascii=False, indent=4), encoding='utf-8')
    temporaire.replace(fichier)


def charger(fichier, valeur_initiale):
    try:
        donnees = json.loads(fichier.read_text(encoding='utf-8'))
    except FileNotFoundError:
        return valeur_initiale
    if not isinstance(donnees, type(valeur_initiale)):
        raise ValueError(f'Format incorrect : {fichier.name}')
    return donnees


def sauvegarder_utilisateur(utilisateur):
    sauvegarder(FICHIER_UTILISATEUR, utilisateur)


def charger_utilisateur():
    return charger(FICHIER_UTILISATEUR, {})


def sauvegarder_depenses(depenses):
    sauvegarder(FICHIER_DEPENSES, depenses)


def charger_depenses():
    return charger(FICHIER_DEPENSES, [])

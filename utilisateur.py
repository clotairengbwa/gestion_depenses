def saisir_utilisateur(utilisateur):
    """Saisir un profil dans le dictionnaire fourni."""
    prenom = input('Prénom : ').strip()
    nom = input('Nom : ').strip()
    while True:
        try:
            age = int(input('Âge : '))
            if age > 0:
                break
        except ValueError:
            pass
        print('Âge invalide.')
    while True:
        courriel = input('Courriel : ').strip()
        if '@' in courriel and all(courriel.split('@', 1)):
            break
        print('Courriel invalide.')
    utilisateur.update(prenom=prenom, nom=nom, age=age, courriel=courriel)


def afficher_utilisateur(utilisateur):
    if not utilisateur:
        print('Aucun profil enregistré.')
    else:
        for cle in ('prenom', 'nom', 'age', 'courriel'):
            print(f'{cle.capitalize()} : {utilisateur[cle]}')


def modifier_utilisateur(utilisateur):
    if utilisateur:
        saisir_utilisateur(utilisateur)
    else:
        print('Aucun profil à modifier.')

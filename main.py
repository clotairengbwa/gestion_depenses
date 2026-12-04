from persistance import (charger_utilisateur, charger_depenses, sauvegarder_utilisateur, sauvegarder_depenses)
from utilisateur import saisir_utilisateur, afficher_utilisateur, modifier_utilisateur
from depenses import (ajouter_depense, modifier_depense, supprimer_depense,
                      afficher_depenses, rechercher_depense, filtrer_periode,
                      filtrer_categorie, filtrer_montant, afficher_statistiques,
                      saisir_date, saisir_montant)


def menu_profil(utilisateur):
    while True:
        choix = input('\n1. Créer le profil\n2. Afficher\n3. Modifier\n0. Retour\nChoix : ')
        if choix == '1':
            saisir_utilisateur(utilisateur)
        elif choix == '2':
            afficher_utilisateur(utilisateur)
        elif choix == '3':
            modifier_utilisateur(utilisateur)
        elif choix == '0':
            return
        else:
            print('Choix invalide.')


def menu_filtre(depenses):
    choix = input('\n1. Période\n2. Catégorie\n3. Montant\n0. Retour\nChoix : ')
    if choix == '1':
        debut, fin = saisir_date('Début : '), saisir_date('Fin : ')
        if debut > fin:
            print('Période invalide.')
            return
        resultat = filtrer_periode(depenses, debut, fin)
    elif choix == '2':
        resultat = filtrer_categorie(depenses, input('Catégorie : '))
    elif choix == '3':
        minimum = saisir_montant('Minimum : ', 0)
        maximum = saisir_montant('Maximum : ', 0)
        if minimum > maximum:
            print('Intervalle invalide.')
            return
        resultat = filtrer_montant(depenses, minimum, maximum)
    elif choix == '0':
        return
    else:
        print('Choix invalide.')
        return
    afficher_depenses(resultat)


def main():
    try:
        utilisateur, depenses = charger_utilisateur(), charger_depenses()
    except (ValueError, OSError) as erreur:
        print(f"Chargement impossible : {erreur}. Données non modifiées.")
        return
    while True:
        print('''\n===== Gestion des dépenses personnelles =====
1. Gérer le profil utilisateur
2. Ajouter une dépense
3. Modifier une dépense
4. Supprimer une dépense
5. Afficher toutes les dépenses
6. Rechercher une dépense
7. Filtrer les dépenses
8. Afficher les statistiques
9. Sauvegarder les données
0. Quitter''')
        choix = input('Votre choix : ').strip()
        try:
            if choix == '1':
                menu_profil(utilisateur)
            elif choix == '2':
                ajouter_depense(depenses)
            elif choix == '3':
                modifier_depense(depenses, int(input('Numéro : ')))
            elif choix == '4':
                supprimer_depense(depenses, int(input('Numéro : ')))
            elif choix == '5':
                afficher_depenses(depenses)
            elif choix == '6':
                indice = rechercher_depense(depenses, int(input('Numéro : ')))
                afficher_depenses([depenses[indice]] if indice != -1 else [])
            elif choix == '7':
                menu_filtre(depenses)
            elif choix == '8':
                afficher_statistiques(depenses)
            elif choix == '9':
                sauvegarder_utilisateur(utilisateur)
                sauvegarder_depenses(depenses)
                print('Données sauvegardées.')
            elif choix == '0':
                sauvegarder_utilisateur(utilisateur)
                sauvegarder_depenses(depenses)
                print('Au revoir !')
                break
            else:
                print('Choix invalide.')
        except OSError as erreur:
            print(f'Erreur de sauvegarde : {erreur}')
        except ValueError:
            print('Valeur invalide.')


if __name__ == '__main__':
    main()

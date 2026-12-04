from datetime import date
import math


def saisir_montant(message='Montant : ', minimum=0.01):
    while True:
        try:
            montant = round(float(input(message).replace(',', '.')), 2)
            if math.isfinite(montant) and montant >= minimum:
                return montant
        except ValueError:
            pass
        print('Montant invalide.')


def saisir_date(message='Date (AAAA-MM-JJ) : '):
    while True:
        try:
            return date.fromisoformat(input(message)).isoformat()
        except ValueError:
            print('Date invalide.')


def saisir_details():
    return {'montant': saisir_montant(), 'categorie': input('Catégorie : ').strip(),
            'date': saisir_date(), 'description': input('Description : ').strip()}


def ajouter_depense(depenses):
    numero = max((d['numero'] for d in depenses), default=0) + 1
    depenses.append({'numero': numero, **saisir_details()})
    print('Dépense ajoutée.')


def rechercher_depense(depenses, numero):
    for indice, depense in enumerate(depenses):
        if depense['numero'] == numero:
            return indice
    return -1


def modifier_depense(depenses, numero):
    indice = rechercher_depense(depenses, numero)
    if indice == -1:
        print('Dépense introuvable.')
    else:
        depenses[indice].update(saisir_details())
        print('Dépense modifiée.')


def supprimer_depense(depenses, numero):
    indice = rechercher_depense(depenses, numero)
    if indice == -1:
        print('Dépense introuvable.')
    else:
        depenses.pop(indice)
        print('Dépense supprimée.')


def afficher_depenses(depenses):
    if not depenses:
        print('Aucune dépense trouvée.')
    for d in depenses:
        print(f"#{d['numero']} | {d['montant']:.2f} $ | {d['categorie']} | {d['date']} | {d['description']}")


def filtrer_periode(depenses, debut, fin):
    return [d for d in depenses if debut <= d['date'] <= fin]


def filtrer_categorie(depenses, categorie):
    return [d for d in depenses if d['categorie'].casefold() == categorie.strip().casefold()]


def filtrer_montant(depenses, minimum, maximum):
    return [d for d in depenses if minimum <= d['montant'] <= maximum]


def montant_total(depenses):
    return round(sum(d['montant'] for d in depenses), 2)


def depense_moyenne(depenses):
    return montant_total(depenses) / len(depenses) if depenses else 0


def depense_maximale(depenses):
    return max(depenses, key=lambda d: d['montant'], default=None)


def total_par_categorie(depenses):
    totaux = {}
    noms = {}
    for d in depenses:
        cle = d['categorie'].casefold()
        nom = noms.setdefault(cle, d['categorie'])
        totaux[nom] = round(totaux.get(nom, 0) + d['montant'], 2)
    return totaux


def afficher_statistiques(depenses):
    print(f'Total : {montant_total(depenses):.2f} $')
    print(f'Moyenne : {depense_moyenne(depenses):.2f} $')
    maximum = depense_maximale(depenses)
    print('Dépense maximale :')
    afficher_depenses([maximum] if maximum else [])
    for categorie, montant in total_par_categorie(depenses).items():
        print(f'{categorie} : {montant:.2f} $')

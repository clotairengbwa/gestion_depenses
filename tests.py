import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
import utilisateur as u
import depenses as d
import persistance as p


class TestsProjet(unittest.TestCase):
    def setUp(self):
        self.depenses = [dict(numero=1, montant=45.5, categorie='Transport', date='2026-12-01', description='Essence'), dict(numero=2, montant=120, categorie='Alimentation', date='2026-12-02', description='Épicerie')]

    def test_profil(self):
        profil = {}
        with patch('builtins.input', side_effect=['Nadine', 'Nadou', '-1', '20', 'invalide', 'n@example.com']):
            u.saisir_utilisateur(profil)
        self.assertEqual(profil['age'], 20)
        with patch('builtins.print') as sortie:
            u.afficher_utilisateur(profil)
            sortie.assert_any_call('Nom : Nadou')
        with patch('builtins.input', side_effect=['Nadine', 'Nadou', '21', 'n@example.com']):
            u.modifier_utilisateur(profil)
        self.assertEqual(profil['age'], 21)

    def test_ajout_modification_suppression(self):
        with patch('builtins.input', side_effect=['-5', '15,50', 'Loisirs', '2026-02-30', '2026-12-03', 'Livre']):
            d.ajouter_depense(self.depenses)
        self.assertEqual(self.depenses[-1]['montant'], 15.5)
        with patch('builtins.input', side_effect=['20', 'Loisirs', '2026-12-03', 'Livre']):
            d.modifier_depense(self.depenses, 3)
        self.assertEqual(self.depenses[-1]['montant'], 20)
        d.supprimer_depense(self.depenses, 3)
        self.assertEqual(len(self.depenses), 2)
        d.supprimer_depense(self.depenses, 99)
        self.assertEqual(len(self.depenses), 2)

    def test_recherche_affichage(self):
        self.assertEqual(d.rechercher_depense(self.depenses, 2), 1)
        self.assertEqual(d.rechercher_depense(self.depenses, 99), -1)
        with patch('builtins.print') as sortie:
            d.afficher_depenses(self.depenses)
            self.assertEqual(sortie.call_count, 2)

    def test_filtres(self):
        self.assertEqual(d.filtrer_categorie(self.depenses, 'transport'), self.depenses[:1])
        self.assertEqual(d.filtrer_periode(self.depenses, '2026-12-02', '2026-12-02'), self.depenses[1:])
        self.assertEqual(d.filtrer_montant(self.depenses, 40, 50), self.depenses[:1])

    def test_statistiques(self):
        self.assertEqual(d.montant_total(self.depenses), 165.5)
        self.assertEqual(d.depense_moyenne(self.depenses), 82.75)
        self.assertEqual(d.depense_maximale(self.depenses), self.depenses[1])
        self.assertEqual(d.total_par_categorie(self.depenses), {'Transport':45.5, 'Alimentation':120})
        self.assertEqual(d.depense_moyenne([]), 0)
        self.assertIsNone(d.depense_maximale([]))

    def test_json(self):
        with TemporaryDirectory() as dossier:
            with patch.object(p, 'FICHIER_UTILISATEUR', Path(dossier)/'u.json'), patch.object(p, 'FICHIER_DEPENSES', Path(dossier)/'d.json'):
                self.assertEqual(p.charger_utilisateur(), {})
                self.assertEqual(p.charger_depenses(), [])
                profil = dict(prenom='Nadine', nom='Nadou', age=20, courriel='n@example.com')
                p.sauvegarder_utilisateur(profil)
                p.sauvegarder_depenses(self.depenses)
                self.assertEqual(p.charger_utilisateur(), profil)
                self.assertEqual(p.charger_depenses(), self.depenses)
                p.FICHIER_DEPENSES.write_text('{', encoding='utf-8')
                with self.assertRaises(ValueError):
                    p.charger_depenses()


if __name__ == '__main__':
    unittest.main(verbosity=2)

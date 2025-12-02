import unittest
import os
from csv_reader import charger_csv, FichierIntrouvableException, PrixNegatifException, LigneInvalideException

class TestCsvReader(unittest.TestCase):
    
    def setUp(self):
        """S'exécute avant CHAQUE test : on crée un fichier temporaire."""
        self.filename = "test_temp.csv"

    def tearDown(self):
        """S'exécute après CHAQUE test : on nettoie (supprime) le fichier."""
        if os.path.exists(self.filename):
            os.remove(self.filename)

    def creer_fichier(self, contenu):
        """Fonction utilitaire pour remplir le fichier de test."""
        with open(self.filename, "w", encoding='utf-8') as f:
            f.write(contenu)

    def test_fichier_introuvable(self):
        # On supprime le fichier pour être sûr qu'il n'existe pas
        if os.path.exists(self.filename):
            os.remove(self.filename)
            
        with self.assertRaises(FichierIntrouvableException):
            charger_csv(self.filename)

    def test_lecture_valide(self):
        self.creer_fichier("1;Stylo;1.50\n2;Cahier;3.00")
        resultat = charger_csv(self.filename)
        self.assertEqual(len(resultat), 2)
        self.assertEqual(resultat[0]['nom'], "Stylo")
        self.assertEqual(resultat[0]['prix'], 1.50)

    def test_prix_negatif(self):
        self.creer_fichier("1;Mauvais; -10.5")
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.filename)

    def test_ligne_invalide_colonnes(self):
        self.creer_fichier("1;ManqueColonne") # Il manque le prix
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.filename)

    def test_ligne_invalide_texte_prix(self):
        self.creer_fichier("1;Stylo;Gratuit") # "Gratuit" n'est pas un float
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.filename)

if __name__ == '__main__':
    unittest.main()
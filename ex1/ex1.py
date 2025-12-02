import logging

# --- 1. Configuration du Logging ---
# Les erreurs seront écrites dans le fichier 'banque.log'
logging.basicConfig(
    filename='banque.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8' # Pour gérer les accents correctement
)

# --- 2. Hiérarchie des Exceptions ---

class TransactionException(Exception):
    """Exception de base pour toutes les erreurs liées aux transactions bancaires."""
    pass

class SoldeInsuffisantException(TransactionException):
    """Levée quand le retrait dépasse le solde."""
    def __init__(self, solde_actuel, montant_demande):
        super().__init__(f"Retrait impossible. Solde: {solde_actuel}€, Demandé: {montant_demande}€")

class MontantNegatifException(TransactionException):
    """Levée quand on tente de déposer ou retirer un montant négatif."""
    def __init__(self, montant):
        super().__init__(f"Le montant ne peut pas être négatif ou nul ({montant}€).")

# --- 3. La Classe Métier ---

class CompteBancaire:
    def __init__(self, nom, solde=0):
        self.nom = nom
        self.solde = solde

    def deposer(self, montant):
        if montant <= 0:
            # On lève l'exception spécifique
            raise MontantNegatifException(montant)
        self.solde += montant
        print(f"[Dépôt] {montant}€ ajouté. Nouveau solde : {self.solde}€")

    def retirer(self, montant):
        if montant <= 0:
            raise MontantNegatifException(montant)
        
        if montant > self.solde:
            # On lève l'exception en passant les détails
            raise SoldeInsuffisantException(self.solde, montant)
            
        self.solde -= montant
        print(f"[Retrait] {montant}€ retiré. Nouveau solde : {self.solde}€")

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde}€")

# --- 4. Scénario de Test ---

if __name__ == '__main__':
    compte = CompteBancaire("Alice", 100)
    compte.afficher()

    print("\n--- Test 1 : Retrait abusif ---")
    try:
        compte.retirer(150)
    except TransactionException as e:
        print(f"Erreur capturée : {e}")
        logging.error(f"Échec transaction (Alice) : {e}")

    print("\n--- Test 2 : Dépôt négatif ---")
    try:
        compte.deposer(-50)
    except TransactionException as e:
        print(f"Erreur capturée : {e}")
        logging.error(f"Tentative de fraude (Alice) : {e}")

    print("\n--- Test 3 : Succès ---")
    try:
        compte.deposer(50)
        compte.retirer(20)
    except TransactionException as e:
        # Ce bloc ne sera pas exécuté ici
        logging.error(f"Erreur inattendue : {e}")
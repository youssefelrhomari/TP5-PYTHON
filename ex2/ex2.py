import logging
import uuid  # Pour créer des identifiants uniques
from typing import List

# --- 1. Configuration du Logger ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("evenement.log"), # Sauvegarde dans un fichier
        logging.StreamHandler()               # Affiche aussi dans la console
    ]
)

# --- 2. Hiérarchie des Exceptions ---

class ReservationException(Exception):
    """Exception de base pour le système de réservation."""
    pass

class CapaciteDepasseeException(ReservationException):
    """Levée quand l'événement est complet."""
    pass

class NombreInvalideException(ReservationException):
    """Levée quand le nombre de places est <= 0."""
    pass

class NomClientInvalideException(ReservationException):
    """Levée quand le nom du client est vide."""
    pass

# --- 3. Classe Métier ---

class Evenement:
    def __init__(self, nom: str, capacite: int):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        # Extension : File d'attente
        self.file_attente: List[str] = []

    def _generer_id_reservation(self) -> str:
        """Génère un ID unique court (ex: A1B2-C3D4)"""
        return str(uuid.uuid4())[:8]

    def reserver(self, nom_client: str, nb_places: int) -> str:
        """
        Tente de réserver des places.
        Retourne l'ID de réservation en cas de succès.
        Lève des exceptions en cas d'erreur.
        """
        
        # Validation 1 : Nom vide
        if not nom_client or not nom_client.strip():
            logging.error("Tentative de réservation avec nom vide/invalide.")
            raise NomClientInvalideException("Le nom du client est obligatoire.")

        # Validation 2 : Nombre de places
        if nb_places <= 0:
            msg = f"Nombre de places invalide ({nb_places}) pour {nom_client}."
            logging.error(msg)
            raise NombreInvalideException(msg)

        # Validation 3 : Capacité
        if self.places_reservees + nb_places > self.capacite:
            logging.warning(f"Capacité dépassée pour {nom_client} (demandé: {nb_places}, reste: {self.places_restantes()}).")
            raise CapaciteDepasseeException("Plus assez de places disponibles.")

        # --- Succès ---
        self.places_reservees += nb_places
        reservation_id = self._generer_id_reservation()
        
        logging.info(f"SUCCÈS: Réservation #{reservation_id} confirmée pour {nom_client} ({nb_places} places).")
        return reservation_id

    def ajouter_file_attente(self, nom_client: str):
        """Ajoute un client à la liste d'attente si c'est complet."""
        self.file_attente.append(nom_client)
        logging.info(f"FILE D'ATTENTE: {nom_client} a été ajouté en liste d'attente.")

    def places_restantes(self):
        return self.capacite - self.places_reservees

    def afficher_etat(self):
        print(f"\n--- État de l'événement '{self.nom}' ---")
        print(f"Places : {self.places_reservees} / {self.capacite}")
        print(f"File d'attente ({len(self.file_attente)}) : {', '.join(self.file_attente)}")
        print("------------------------------------------\n")


# --- 4. Scénario d'utilisation ---

if __name__ == '__main__':
    concert = Evenement("Concert PythonRock", capacite=5)

    clients = [
        ("Alice", 2),
        ("", 1),          # Erreur : Nom vide
        ("Bob", -3),      # Erreur : Nombre négatif
        ("Charlie", 2),
        ("David", 2)      # Erreur : Capacité (2+2+2 = 6 > 5)
    ]

    print("=== DÉBUT DES RÉSERVATIONS ===\n")

    for nom, nb in clients:
        try:
            print(f"> Traitement de {nom} pour {nb} places...")
            id_resa = concert.reserver(nom, nb)
            print(f"  -> Ticket généré : {id_resa}")

        except NomClientInvalideException as e:
            print(f"  [X] Erreur de saisie : {e}")

        except NombreInvalideException as e:
            print(f"  [X] Erreur mathématique : {e}")

        except CapaciteDepasseeException as e:
            print(f"  [!] Complet ! Tentative d'ajout en file d'attente...")
            # Logique de repli (Fallback logic)
            concert.ajouter_file_attente(nom)

        except ReservationException as e:
           
            print(f"  [X] Autre erreur de réservation : {e}")
            
    concert.afficher_etat()
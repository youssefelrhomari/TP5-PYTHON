import os
import logging
from csv_reader import (
    charger_csv, 
    FichierIntrouvableException, 
    LigneInvalideException, 
    PrixNegatifException, 
    CsvException
)

# Configuration simple d'un fichier de log
logging.basicConfig(filename='erreurs.log', level=logging.ERROR, format='%(asctime)s - %(message)s')

def main():
    dossier_courant = os.path.dirname(os.path.abspath(__file__))
    fichier_cible = os.path.join(dossier_courant, "articles.csv")

    print(f"--- Chargement de {fichier_cible} ---")

    try:
        data = charger_csv(fichier_cible)
        
        # Si on arrive ici, c'est que tout s'est bien passé (Flux nominal)
        print(f"Succès ! {len(data)} articles chargés.")
        for art in data:
            print(f"- {art['nom']} : {art['prix']}€")

    # --- Gestion des erreurs (Flux d'exception) ---
    
    except FichierIntrouvableException:
        print("ERREUR CRITIQUE : Le fichier demandé n'existe pas.")
        print("Conseil : Vérifiez le nom du fichier ou son chemin.")

    except PrixNegatifException as e:
        print(f"ERREUR MÉTIER : Un prix est incorrect.")
        print(f"Détail : {e}")
        logging.error(f"Prix invalide dans {fichier_cible} : {e}")

    except LigneInvalideException as e:
        print(f"ERREUR DE FORMAT : Le fichier est corrompu.")
        print(f"Détail : {e}")
        logging.error(f"Format invalide dans {fichier_cible} : {e}")

    except CsvException as e:
        # Attrape toutes les autres erreurs CsvException non gérées au-dessus
        print(f"ERREUR GÉNÉRIQUE CSV : {e}")

    except Exception as e:
        # Filet de sécurité pour les bugs de code imprévus
        print(f"BUG IMPRÉVU : {e}")
        logging.critical(f"Crash inattendu : {e}")

if __name__ == "__main__":
    main()
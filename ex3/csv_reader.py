import os

# --- 1. Définition de la hiérarchie d'exceptions ---

class CsvException(Exception):
    """Exception mère pour toutes les erreurs liées au CSV."""
    pass

class FichierIntrouvableException(CsvException):
    """Levée si le fichier n'existe pas."""
    pass

class LigneInvalideException(CsvException):
    """Levée si une ligne est mal formée (manque de colonnes, etc.)."""
    pass

class PrixNegatifException(CsvException):
    """Levée si le prix est inférieur ou égal à 0."""
    pass

# --- 2. La fonction de lecture (Logique métier) ---

def charger_csv(chemin_fichier: str) -> list:
    """
    Lit un fichier CSV (id;nom;prix) et retourne une liste de dictionnaires.
    Lève des exceptions CsvException en cas d'erreur.
    """
    
    # Vérification 1 : Existence du fichier
    if not os.path.exists(chemin_fichier):
        raise FichierIntrouvableException(f"Le fichier '{chemin_fichier}' est introuvable.")

    articles = []

    try:
        with open(chemin_fichier, 'r', encoding='utf-8') as f:
            for numero_ligne, ligne in enumerate(f, start=1):
                ligne = ligne.strip()
                
                # On ignore les lignes vides
                if not ligne:
                    continue

                colonnes = ligne.split(';')

                # Vérification 2 : Format (3 colonnes attendues)
                if len(colonnes) != 3:
                    raise LigneInvalideException(
                        f"Ligne {numero_ligne} invalide : attendu 3 colonnes, trouvé {len(colonnes)}."
                    )

                id_art, nom, prix_str = colonnes

                # Vérification 3 : Le prix est-il un nombre ?
                try:
                    prix = float(prix_str)
                except ValueError:
                    raise LigneInvalideException(
                        f"Ligne {numero_ligne} : le prix '{prix_str}' n'est pas un nombre valide."
                    )

                # Vérification 4 : Le prix est-il positif ?
                if prix <= 0:
                    raise PrixNegatifException(
                        f"Ligne {numero_ligne} : le prix ({prix}€) ne peut pas être négatif ou nul."
                    )

                # Si tout est bon, on ajoute
                articles.append({
                    "id": id_art,
                    "nom": nom,
                    "prix": prix
                })

    except PermissionError:
        # On peut wrapper une erreur système dans notre exception métier
        raise CsvException(f"Permission refusée pour lire '{chemin_fichier}'.")

    return articles
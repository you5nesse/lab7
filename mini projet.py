def moyenne(notes):
    """Calcule la moyenne d'une liste de notes (retourne 0 si vide)."""
    if not notes:
        return 0
    return sum(notes) / len(notes)
def appliquer_bonus(notes, bonus=1):
    """Renvoie une nouvelle liste avec un bonus, limité à 20."""
    return [min(note + bonus, 20) for note in notes]
def filtrer_notes(notes, seuil):
    """Conserve uniquement les notes ≥ seuil."""
    return [note for note in notes if note >= seuil]
def min_max(notes):
     """detriminer le maximum et le minimum."""
     if not notes:      
        return 0
     return (min(notes),max(notes))
def normaliser(notes, sur=20):  
    for note in notes:
      if not notes:      
        return 0  
    return[((note/100)*sur)    for note in notes if note>=20 and note<=100(note/100)*sur]
          
def rapport(notes, bonus=1, seuil=12, titre="Rapport des notes"):
    """Génère un rapport texte regroupant les infos principales."""
    notes_bonus = appliquer_bonus(notes, bonus)
    notes_valides = filtrer_notes(notes, seuil)
    MIN , MAX = min_max(notes)
    lignes = [
        f"=== {titre} ===",
        f"Notes originales : {notes}",
        f"Notes bonus (+{bonus}) : {notes_bonus}",
        f"Moyenne initiale : {moyenne(notes):.2f}",
        f"Moyenne bonus : {moyenne(notes_bonus) : .2f}",
        f"Notes ≥ {seuil} : {notes_valides} (total {len(notes_valides)})",
        f"Max: {MAX:.2f} ,Min: {MIN:.2f}",
        f"normaliser les notes sur 20 {normaliser(notes)}",
        
    ]
    return "\n".join(lignes)
if __name__ == "__main__":
    notes = [12, 9, 15, 8, 17, 13, 19, 10]
    print(rapport(notes))
    print(rapport(notes, bonus=1.5, seuil=10, titre="Rapport avancé"))



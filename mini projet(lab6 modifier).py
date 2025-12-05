notes = [12, 9, 15, 8, 17, 7, 19, 10,14,16]
total = 0
nb_notes = len(notes)
seuil = 12
if not notes:
    print("Aucune note à traiter.")
    exit()
def moyenne(notes):    
   for note in notes:
    total += note
   return(total /  nb_notes)
def notes_bonus(notes):
   return([min(note + 1, 20) for note in notes])
seuil = 12
def notes_valides(notes):
   return([note for note in notes if note >= seuil])
def moyenne_initiale(notes):
  return(sum(notes) / nb_notes)
def moyenne_bonus(notes):
    
    return((sum(notes) / nb_notes)+1)
def top3(notes):
    return(sorted(notes, reverse=True)[:3])
def notes_100(notes, sur=100):
    return([(note / 20) * sur for note in notes ])
note_bonus = notes_bonus(notes)
def min_max(notes):
     """detriminer le maximum et le minimum."""
     if not notes:      
        return 0
     return (min(notes),max(notes))
MIN , MAX = min_max(notes)    
lignes = []
lignes.append("=== Rapport des notes ===")
lignes.append(f"Nombre d'étudiants : {nb_notes}")
lignes.append(f"Notes originales : {notes}")
lignes.append(f"Top 3 des notes : {top3(notes)}")
lignes.append(f"Notes après bonus : {notes_bonus(notes)}")
lignes.append(f"Notes sur 100 : { notes_100(notes)}")
lignes.append(f"Max des notes: {MAX:.2f} ,Min des notes: {MIN:.2f}",)
lignes.append(f"Moyenne initiale : {moyenne_initiale(notes):.2f}")
lignes.append(f"Moyenne après bonus : {moyenne_bonus(notes):.2f}")
lignes.append(f"Notes ≥ {seuil} : {notes_valides(notes)} (soit {len(notes_valides(notes))} étudiants)")
lignes.append("Détails par étudiant :")
def details(notes):
 for index, note in enumerate(notes, start=1):
    bonus = note_bonus[index - 1]
    lignes.append(f"  Étudiant {index:02d} — note {note:>5.2f} → bonus {bonus:>5.2f}")
    if note >= seuil:
       lignes.append(f"  → est valide")
    else:
       lignes.append(f"  → va passer un rattrapage")
print(details(notes))    
rapport7 = "\n".join(lignes)
print(rapport7)
with open("rapport_notes.txt", "w", encoding="utf-8") as f:
    f.write(rapport7)

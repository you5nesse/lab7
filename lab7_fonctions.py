def saluer():
    print("Bonjour depuis une fonction !")
    print("Ravi de te voir")


saluer()
def bonjour(prenom):
    print(f"Salut {prenom} !")

bonjour("Alice")
bonjour("Mohamed")
def presentation(nom, age):
     print(f" Je m’appelle {nom}, et j'ai {age} ans")
presentation("younesse", 18)
presentation("omaar", 20)
def additionner(a, b):
    total = a + b
    return total

resultat = additionner(3, 5)
print("Résultat :", resultat)

def calcul_ttc(prix_ht=90, taux=0.2):
    prix_ttc = prix_ht * (1 + taux)
    return prix_ttc
print(calcul_ttc())           
print(calcul_ttc(100, 0.055))    
print(calcul_ttc(prix_ht=50, taux=0.1))
compteur = 0
def incrementer():
    global compteur
    compteur += 1

incrementer()
incrementer()
print(compteur) 
def afficher_message(message, prefix="[INFO]"):
    print(f"{prefix} {message}")
print(afficher_message("Erreur", prefix="[ERREUR]"))
def somme(*args):
    total = 0
    for valeur in args:
        total += valeur
    return total

print(somme(1, 2))
print(somme(1, 2, 3, 4))
  
def produit(*args):
    resultat = 1
    for valeur in args:
        resultat *= valeur
    return resultat
print(produit())
print(produit(1,2, 3, 4))
print(produit(0,2, 50, 9))


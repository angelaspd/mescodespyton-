import os
from collections import Counter
print("Dossier actuel:", os.getcwd())
print("Fichiers présents :", os.listdir("."))
nombres= []
produit= 1
with open ("input.txt","r") as fichier:
    for i, ligne in enumerate(fichier):
        if i< 3:
            print(f"Ligne {i} brute : {repr(ligne)}")
        ligne= ligne.strip()
        if ligne:
            elements = ligne.split()
        if len(elements)> 0:
            nombres.append(int(elements[0]))
compteur = Counter(nombres)
print("compteur:", compteur)
top_3= compteur.most_common()[:-4:-1]
print("top_3:", top_3)
top_3_nombres = [nombre for nombre , freq in top_3]
print("top_3_nombres:", top_3_nombres)
for nombre in top_3_nombres :
     produit= produit*nombre
print(f"The result is {produit}")




print("Entrez votre texte (tapez 'FIN' pour terminer) :")
lignes = []
while True:
    ligne = input()
    if ligne == "FIN":
        break
    lignes.append(ligne)
texte = " ".join(lignes)
phrases=texte.split(".")
mots=texte.split(" ")
frequences={}
uniques=set()
palindromes=[]
ponctuations = [".", ",", "!", "?", ";", ":"]
longueur_total=0
for mot in mots:
    longueur_total+=len(mot)
    uniques.add(mot)
    if mot in frequences:
        frequences[mot]+=1
    else :
        frequences[mot]=1
    if mot == mot[::-1] and len(mot)>1:
        palindromes.append(mot)
longueur_moyenne=longueur_total/len(mots)
max_freq=max(frequences.values())
min_freq=min(frequences.values())
plus_utilise=[mot for mot in frequences if frequences[mot]==max_freq]
moins_utilise=[mot for mot in frequences if frequences[mot]==min_freq]

#analyse grammatical
nbPhrases=len(phrases)
longueur_phrases=[len(p.split()) for p in phrases]
types_ponctuations=[c for c in texte if c in ponctuations]
nombreDePonctuations={}
for p in types_ponctuations:
    if p in nombreDePonctuations:
        nombreDePonctuations[p]+=1
    else:
        nombreDePonctuations[p]=1
majuscules = [mot for mot in mots if mot != "" and mot[0].isupper()]
minuscules = [mot for mot in mots if mot.islower()]
numeriques = [mot for mot in mots if mot.isdigit()]

def par_frequence(x):
    return x[1]
top10=sorted(frequences.items(),key=par_frequence, reverse=True)[:10]
phrases_traitees=[p.strip() for p in phrases if p.strip() != ""]
diversite=len(uniques)
patterns=[mot for mot in frequences.keys() if frequences[mot]>1]

print("     Analyse lexical:\n")
print("Nombre total des mots:",len(mots))
print("Longueur moyenne des mots:",longueur_moyenne)
print("Mots les plus utilisees:",plus_utilise)
print("Mots les moins utilisees:",moins_utilise)
print("Palindromes:",palindromes)
print("     Analyse grammatical:")
print("Nombre de phrases:",nbPhrases)
print("Longueur de phrases:",longueur_phrases)
print("Types de ponctuations utilises:",list(nombreDePonctuations.keys()))
print("frequences des ponctuations :",nombreDePonctuations)
print("Statistiques par type de mot :")
print("Mots en majuscule :", len(majuscules))
print("Mots en minuscule :", len(minuscules))
print("Mots numériques :", len(numeriques))
print("     Rapport")
print("Top 10 des mots : ",top10)
print("Les phrases les plus longues :",phrases_traitees[:3])
print("Diversite du vocabulaire :",diversite)
print("Patterns repetitif",patterns)
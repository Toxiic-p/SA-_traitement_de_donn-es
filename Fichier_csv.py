import csv
import matplotlib.pyplot as plt
import collections
fic=str(input("Entrez le nom de votre fichier : "))

def Lecture_fichier():
    table=[]
    with open(fic,newline='',encoding='UTF-8') as csvfile:
        reader=csv.reader(csvfile,delimiter=',')
        for row in reader:
            table.append(row)
    return table


tab = Lecture_fichier()

if not tab[0][2].isdigit():
    entete = tab.pop(0)

del tab[6]
tab.append(['Nevermind(Remastered)', 'Nirvana', '1991', '6', '49'])

durees = [float(row[4]) for row in tab]
print("Durée moyenne des albums :", round(sum(durees) / len(durees), 2))

tab.sort(key=lambda row: int(row[2]))
print(tab)

effectifs = collections.Counter(int(row[2]) for row in tab)
annees = sorted(effectifs)
cumules = []
total = 0
for a in annees:
    total += effectifs[a]
    cumules.append(total)
print(dict(zip(annees, cumules)))

plt.step(annees, cumules, where='post')
plt.scatter(annees, cumules)
plt.xlabel("Année")
plt.ylabel("Effectif cumulé croissant")
plt.title("Albums sortis (effectifs cumulés croissants)")
plt.grid(True)
plt.show()
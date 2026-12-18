from math import sqrt                             # # importe la racine carrée
import matplotlib.pyplot as plt                   # importe l'outil pour faire les graphiques  

NOM_FICHIER = r"C:\Users\alain\Desktop\Projet\altitude_temperature.csv" # fonction qui lit le fichier

def lire_fichier(nom):                          # fonction qui lit le fichier
    mesures = []                                # liste vide pour stocker les mesures
    f = open(nom, "r", encoding="utf-8")        # ouvre le fichier en lecture
    f.readline()                                # saute la première ligne (en-tête)
    for ligne in f:                             # pour chaque ligne du fichier
        ligne = ligne.strip()                   # enlève le retour à la ligne
        if ligne == "":                         # si la ligne est vide
            continue                            # on passe à la suivante
        champs = ligne.split(";")               # coupe la ligne à chaque ";"
        if champs[9] == "":                     # si la température est absente
            continue                            # on passe à la suivante
        num_poste = champs[0]                   # numéro de la station
        altitude = float(champs[5])             # altitude en nombre
        date = champs[6]                        # date AAAAMMJJ
        temperature = float(champs[9])          # température moyenne en nombre
        mesures.append((num_poste, altitude, date, temperature))  # ajoute la mesure à la liste
    f.close()                                   # ferme le fichier
    return mesures                              # renvoie la liste des mesures 
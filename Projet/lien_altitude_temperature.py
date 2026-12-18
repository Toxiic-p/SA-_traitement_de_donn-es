from math import sqrt
import matplotlib.pyplot as plt

NOM_FICHIER = r"C:\Users\alain\Desktop\Projet\altitude_temperature.csv"

def lire_fichier(nom):
    """Lit le CSV et renvoie une liste de mesures :
    (num_poste, altitude, date, temperature_moyenne)"""
    mesures = []
    f = open(nom, "r", encoding="utf-8")
    f.readline()                          
    for ligne in f:
        ligne = ligne.strip()
        if ligne == "":
            continue
        champs = ligne.split(";")
        if champs[9] == "":               
            continue
        num_poste = champs[0]
        altitude = float(champs[5])
        date = champs[6]
        temperature = float(champs[9])
        mesures.append((num_poste, altitude, date, temperature))
    f.close()
    return mesures
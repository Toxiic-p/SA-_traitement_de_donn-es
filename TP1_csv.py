import csv

import matplotlib.pyplot as plt


def Lecture_fichier(nom_fichier):
    with open(nom_fichier, newline="", encoding="utf-8-sig") as csvfile:
        premiere_ligne = csvfile.readline()
        csvfile.seek(0)
        separateur = ";" if premiere_ligne.count(";") > premiere_ligne.count(",") else ","
        reader = csv.DictReader(csvfile, delimiter=separateur)

        if reader.fieldnames is None:
            raise ValueError(f"Le fichier {nom_fichier} est vide ou ne contient pas d'en-tête.")

        if "Nom de la commune" in reader.fieldnames:
            colonnes = {
                "region": "Nom de la région",
                "nom": "Nom de la commune",
                "departement": "Code département",
                "code_commune": "Code commune",
                "pm": "Population municipale",
                "pcap": "Population comptée à part",
                "ptot": "Population totale",
            }
            colonnes_requises = set(colonnes.values())
        elif "COM" in reader.fieldnames and "Commune" in reader.fieldnames:
            colonnes = {
                "region": "Région",
                "nom": "Commune",
                "code_commune": "COM",
                "pm": "PMUN",
                "pcap": "PCAP",
                "ptot": "PTOT",
            }
            colonnes_requises = set(colonnes.values())
        else:
            raise ValueError(f"Les colonnes du fichier {nom_fichier} ne sont pas reconnues.")

        colonnes_absentes = colonnes_requises.difference(reader.fieldnames)
        if colonnes_absentes:
            raise ValueError(
                f"Colonnes absentes dans {nom_fichier} : {', '.join(sorted(colonnes_absentes))}"
            )

        table = []
        for row in reader:
            code = row[colonnes["code_commune"]]
            if "departement" in colonnes:
                code = row[colonnes["departement"]] + code
            table.append(
                {
                    "region": row[colonnes["region"]],
                    "nom": row[colonnes["nom"]],
                    "code": code,
                    "pm": int(row[colonnes["pm"]]),
                    "pcap": int(row[colonnes["pcap"]]),
                    "ptot": int(row[colonnes["ptot"]]),
                }
            )

    return table


def population_recherchee(table):
    region = input("Entrez le nom de la région (version 2023) : ").strip()
    lignes_region = [
        row for row in table if row["region"].casefold() == region.casefold()
    ]
    if not lignes_region:
        raise ValueError(f"La région « {region} » n'a pas été trouvée dans le fichier 2023.")

    commune = input("Entrez le nom de la commune : ").strip()
    correspondances = [
        row for row in lignes_region if row["nom"].casefold() == commune.casefold()
    ]
    if len(correspondances) != 1:
        raise ValueError(
            f"{len(correspondances)} commune(s) nommée(s) « {commune} » trouvée(s) "
            f"dans la région « {region} »."
        )
    return correspondances[0]


def population_annee_1(table, code_commune):
    correspondances = [row for row in table if row["code"] == code_commune]
    if not correspondances:
        raise ValueError(
            f"La commune de code INSEE {code_commune} n'existe pas dans les données de 2008."
        )
    return correspondances[0]


def comparaison_populations_par_annees():
    donnees_2008 = Lecture_fichier("donnees_2008.csv")
    donnees_2023 = Lecture_fichier("donnees_2023.csv")
    commune_2023 = population_recherchee(donnees_2023)
    commune_2008 = population_annee_1(donnees_2008, commune_2023["code"])

    types_population = (
        ("pm", "Population municipale"),
        ("pcap", "Population comptée à part"),
        ("ptot", "Population totale"),
    )

    print(f"\nComparaison pour {commune_2023['nom']} (code INSEE {commune_2023['code']})")
    print(f"{'Type':<28} {'2008':>10} {'2023':>10} {'Écart':>10} {'Évolution':>12}")
    for cle, libelle in types_population:
        valeur_2008 = commune_2008[cle]
        valeur_2023 = commune_2023[cle]
        ecart = valeur_2023 - valeur_2008
        evolution = f"{ecart / valeur_2008 * 100:+.2f}%" if valeur_2008 else "n/d"
        print(
            f"{libelle:<28} {valeur_2008:>10} {valeur_2023:>10} "
            f"{ecart:>+10} {evolution:>12}"
        )

    annees = [2008, 2023]
    for cle, libelle in types_population:
        plt.plot(
            annees,
            [commune_2008[cle], commune_2023[cle]],
            marker="o",
            label=libelle,
        )
    plt.xlabel("Année")
    plt.ylabel("Nombre d'habitants")
    plt.title(f"Population de {commune_2023['nom']} : 2008 et 2023")
    plt.xticks(annees)
    plt.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    comparaison_populations_par_annees()

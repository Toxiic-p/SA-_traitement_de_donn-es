import csv

import matplotlib.pyplot as plt


FICHIERS_ANNEES = {
    2008: "donnees_2008.csv",
    2016: "donnees_2016.csv",
    2021: "donnees_2021.csv",
    2023: "donnees_2023.csv",
}


def charger_noms_communes():
    with open("metadonnees_communes.csv", newline="", encoding="utf-8-sig") as fichier:
        reader = csv.DictReader(fichier, delimiter=";")
        colonnes_requises = {"cod_var", "cod_mod", "lib_mod"}
        if reader.fieldnames is None or not colonnes_requises.issubset(reader.fieldnames):
            raise ValueError("Les colonnes du fichier metadonnees_communes.csv sont invalides.")
        return {
            row["cod_mod"]: row["lib_mod"]
            for row in reader
            if row["cod_var"] == "COM"
        }


def Lecture_fichier(nom_fichier, noms_communes):
    with open(nom_fichier, newline="", encoding="utf-8-sig") as csvfile:
        premiere_ligne = csvfile.readline()
        csvfile.seek(0)
        separateur = ";" if premiere_ligne.count(";") > premiere_ligne.count(",") else ","
        reader = csv.DictReader(csvfile, delimiter=separateur)

        if reader.fieldnames is None:
            raise ValueError(f"Le fichier {nom_fichier} est vide ou ne contient pas d'en-tête.")

        if "Nom de la commune" in reader.fieldnames:
            colonnes = {
                "nom": "Nom de la commune",
                "departement": "Code département",
                "code_commune": "Code commune",
                "pm": "Population municipale",
                "pcap": "Population comptée à part",
                "ptot": "Population totale",
            }
            colonnes_requises = set(colonnes.values())
        elif {"COM", "PMUN", "PCAP", "PTOT"}.issubset(reader.fieldnames):
            colonnes = {
                "code_commune": "COM",
                "pm": "PMUN",
                "pcap": "PCAP",
                "ptot": "PTOT",
            }
            if "Commune" in reader.fieldnames:
                colonnes["nom"] = "Commune"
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
            if "nom" in colonnes:
                nom = row[colonnes["nom"]]
            elif code in noms_communes:
                nom = noms_communes[code]
            else:
                raise ValueError(
                    f"Le code commune {code} de {nom_fichier} est absent des métadonnées."
                )
            table.append(
                {
                    "nom": nom,
                    "code": code,
                    "pm": int(row[colonnes["pm"]]),
                    "pcap": int(row[colonnes["pcap"]]),
                    "ptot": int(row[colonnes["ptot"]]),
                }
            )

    return table


def population_recherchee(table):
    recherche = input(
        "Entrez le nom de la commune ou son code INSEE (ex. Auxerre ou 89024) : "
    ).strip()
    correspondances = [row for row in table if row["code"].casefold() == recherche.casefold()]
    if not correspondances:
        correspondances = [
            row for row in table if row["nom"].casefold() == recherche.casefold()
        ]
    if len(correspondances) != 1:
        raise ValueError(
            f"{len(correspondances)} commune(s) trouvée(s) pour « {recherche} ». "
            "Utilisez un nom exact ou un code INSEE complet."
        )
    return correspondances[0]


def population_annee_1(table, code_commune):
    return next((row for row in table if row["code"] == code_commune), None)


def comparaison_populations_par_annees():
    noms_communes = charger_noms_communes()
    donnees = {
        annee: Lecture_fichier(nom_fichier, noms_communes)
        for annee, nom_fichier in FICHIERS_ANNEES.items()
    }
    commune_2023 = population_recherchee(donnees[2023])
    commune_par_annee = {
        annee: population_annee_1(table, commune_2023["code"])
        for annee, table in donnees.items()
    }

    types_population = (
        ("pm", "Population municipale"),
        ("pcap", "Population comptée à part"),
        ("ptot", "Population totale"),
    )

    print(f"\nComparaison pour {commune_2023['nom']} (code INSEE {commune_2023['code']})")
    annees = list(FICHIERS_ANNEES)
    entete_annees = "".join(f"{annee:>10}" for annee in annees)
    print(f"{'Type':<28}{entete_annees}{'Écart':>10}{'Évolution':>12}")
    for cle, libelle in types_population:
        valeurs = [
            commune_par_annee[annee][cle]
            if commune_par_annee[annee] is not None
            else None
            for annee in annees
        ]
        valeurs_affichees = "".join(
            f"{valeur:>10}" if valeur is not None else f"{'N/D':>10}"
            for valeur in valeurs
        )
        if valeurs[0] is not None and valeurs[-1] is not None:
            ecart = valeurs[-1] - valeurs[0]
            evolution = (
                f"{ecart / valeurs[0] * 100:+.2f}%" if valeurs[0] else "n/d"
            )
            ecart_affiche = f"{ecart:>+10}"
        else:
            evolution = "n/d"
            ecart_affiche = f"{'N/D':>10}"
        print(
            f"{libelle:<28}{valeurs_affichees}{ecart_affiche}{evolution:>12}"
        )

    figure, axes = plt.subplots(
        len(types_population), 1, sharex=True, figsize=(8, 8)
    )
    for axe, (cle, libelle) in zip(axes, types_population):
        axe.plot(
            annees,
            [
                commune_par_annee[annee][cle]
                if commune_par_annee[annee] is not None
                else float("nan")
                for annee in annees
            ],
            marker="o",
        )
        axe.set_title(libelle)
        axe.set_ylabel("Habitants")
        axe.grid(True)
    axes[-1].set_xlabel("Année")
    axes[-1].set_xticks(annees)
    figure.suptitle(
        f"Population de {commune_2023['nom']} selon l'année de recensement"
    )
    figure.tight_layout()
    plt.show()


if __name__ == "__main__":
    comparaison_populations_par_annees()

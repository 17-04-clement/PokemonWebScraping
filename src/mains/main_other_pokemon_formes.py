from src.utils import get_page_soup, extract_alternative_forms
import csv

POKEMON = ["Morphéo", "Deoxys", "Cheniselle", "Motisma", "Dialga", "Palkia", "Arceus", "Giratina", "Shaymin",
           "Bargantua", "Darumacho", "Boréas", "Fulguris", "Démétéros", "Kyurem_Blanc", "Kyurem_Noir", "Meloetta",
           "Amphinobi", "Mistigrix", "Exagide", "Pitrouille", "Banshitrouye", "Zygarde", "Hoopa", "Plumeline",
           "Lougaroc", "Froussardine", "Silvallié", "Météno", "Necrozma", "Necrozma_Crinière_du_Couchant", "Necrozma_Ailes_de_l'Aurore",
           "Darumacho_de_Galar", "Salarsen", "Bekaglaçon", "Wimessir", "Zacian", "Zamazenta", "Shifours", "Sylveroy,_le_Cavalier_du_Froid",
           "Sylveroy,_le_Cavalier_d'Effroi", "Ursaking", "Amovénus", "Paragruel","Fragroin", "Tapatoès", "Superdofin", "Tauros_de_Paldea",
           "Deusolourdo", "Mordudor", "Ogerpon", "Terapagos"]

if __name__ == "__main__":

    with open("./data/pokedex_other_pokemon_formes.csv", mode="w", newline="", encoding="utf-8-sig") as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow([
            "numero_pokedex", "nom", "type1", "type2", "generation", "poids_kg", "taille_m", "categorie",
            "talent1", "talent2", "talent_cache", "ancien_talent", "pct_femelle", "pct_male", "couleur",
            "pv", "attaque", "defense", "attaque_speciale", "defense_speciale", "vitesse",
            "description", "image_url"
        ])

        for pokemon in POKEMON:

            try:

                print(f"Traitement des formes de {pokemon}...")

                soup = get_page_soup(pokemon)
                formes = extract_alternative_forms(soup, pokemon)

                for f in formes:

                    writer.writerow([
                        f["numero_pokedex"], f["nom"], f["type1"], f["type2"], f["generation"],
                        f["poids_kg"], f["taille_m"], f["categorie"], f["talent1"], f["talent2"],
                        f["talent_cache"], f["ancien_talent"], f["pct_femelle"], f["pct_male"],
                        f["couleur"], f["pv"], f["attaque"], f["defense"],
                        f["attaque_speciale"], f["defense_speciale"], f["vitesse"],
                        f["description"], f["image_url"]
                    ])

            except Exception as e:
                print(f"❌ Erreur pour {pokemon} : {e}")

    print("Extraction des formes alternatives terminée ! ✅")

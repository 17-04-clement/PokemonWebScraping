from utils import get_page_soup, extract_description, extract_generation, extract_types, extract_weight, extract_height, extract_category, extract_talents, extract_gender, extract_color, extract_base_stats, extract_image_url
import csv

POKEMON = ["Arcko", "Massko", "Jungko", "Poussifeu", "Galifeu", "Braségali", "Gobou", "Flobio", "Laggron", "Medhyèna", "Grahyèna", "Zigzaton", "Linéon", "Chenipotte", "Armulys", 
           "Charmillon", "Blindalys", "Papinox", "Nénupiot", "Lombre", "Ludicolo", "Grainipiot", "Pifeuil", "Tengalice", "Nirondelle", "Hélédelle", "Goélise", "Bekipan", "Tarsal", 
           "Kirlia", "Gardevoir", "Arakdo", "Maskadra", "Balignon", "Chapignon", "Parecool", "Vigoroth", "Monaflèmit", "Ningale", "Ninjask", "Munja", "Chuchmur", "Ramboum", "Brouhabam", 
           "Makuhita", "Hariyama", "Azurill", "Tarinor", "Skitty", "Delcatty", "Ténéfix", "Mysdibule", "Galekid", "Galegon", "Galeking", "Méditikka", "Charmina", "Dynavolt", "Élecsprint", 
           "Posipi", "Négapi", "Muciole", "Lumivole", "Rosélia", "Gloupti", "Avaltout", "Carvanha", "Sharpedo", "Wailmer", "Wailord", "Chamallot", "Camérupt", "Chartor", "Spoink", 
           "Groret", "Spinda", "Kraknoix", "Vibraninf", "Libégon", "Cacnea", "Cacturne", "Tylton", "Altaria", "Mangriff", "Séviper", "Séléroc", "Solaroc", "Barloche", "Barbicha", 
           "Écrapince", "Colhomard", "Balbuto", "Kaorine", "Lilia", "Vacilys", "Anorith", "Armaldo", "Barpau", "Milobellus", "Morphéo", "Kecleon", "Polichombr", "Branette", "Skelénox", 
           "Téraclope", "Tropius", "Éoko", "Absol", "Okéoké", "Stalgamin", "Oniglali", "Obalie", "Phogleur", "Kaimorse", "Coquiperl", "Serpang", "Rosabyss", "Relicanth", "Lovdisc", 
           "Draby", "Drackhaus", "Drattak", "Terhal", "Métang", "Métalosse", "Regirock", "Regice", "Registeel", "Latias", "Latios", "Kyogre", "Groudon", "Rayquaza", "Jirachi", "Deoxys"]


# Liste des Pokémon à traiter
if __name__ == "__main__":

    # Ouverture du fichier CSV en mode écriture
    with open("data/pokedex3g.csv", mode="w", newline="", encoding="utf-8-sig") as csvfile:

        # Création du fichier CSV et écriture de l'en-tête
        writer = csv.writer(csvfile)
        writer.writerow(["Nom", "Types", "Génération", "Poids", "Taille", "Catégorie", "Talents", "Genre", "Couleur", "PV", "Attaque", "Défense", "Attaque Spéciale", "Défense Spéciale", "Vitesse", "Description", "Image URL"])

        for pokemon in POKEMON:

            try:

                print(f"Traitement de {pokemon}...")

                soup = get_page_soup(pokemon)

                weight = extract_weight(soup)
                height = extract_height(soup)
                genre = extract_gender(soup)
                color = extract_color(soup)
                category = extract_category(soup)
                description = extract_description(soup)
                generation = extract_generation(soup)
                image_url = extract_image_url(soup)
                types = extract_types(soup)
                talent = extract_talents(soup)
                nb_tables_stats, stats = extract_base_stats(soup)

                # # Affichage console :
                # print(f"Types: {', '.join(types) if types else 'Aucun type trouvé'}")
                # print(f"Génération: {generation}")
                # print(f"Poids: {weight}")
                # print(f"Taille: {height}")
                # print(f"Genre: {genre if genre else 'Pokémon Asexué'}")
                # print(f"Couleur: {color if color else 'Couleur non trouvée'}")
                # print(f"Catégorie: {category}")
                # print(f"Talents: {', '.join(talent) if talent else 'Aucune capacité trouvée'}")
                # for i in range(nb_tables_stats):
                #     print(f"Statistiques de la forme {i+1} :")
                #     for stat in ["PV", "Attaque", "Défense", "Attaque Spéciale", "Défense Spéciale", "Vitesse"]:
                #         print(f"{stat} : {stats[i].get(stat, 'Non trouvé')}")
                # print(f"Description: {description}")
                # print(f"Image URL: {image_url if image_url else 'Aucune image trouvée'}")
                # print("-" * 40)

                # Sauvegarde CSV
                for i in range(nb_tables_stats):
                    writer.writerow([
                        pokemon,
                        ", ".join(types or []),
                        generation or "",
                        weight or "",
                        height or "",
                        category or "",
                        ", ".join(talent or []),
                        genre or "",
                        color or "",
                        stats[i].get("PV", ""),
                        stats[i].get("Attaque", ""),
                        stats[i].get("Défense", ""),
                        stats[i].get("Attaque Spéciale", ""),
                        stats[i].get("Défense Spéciale", ""),
                        stats[i].get("Vitesse", ""),
                        description or "",
                        image_url or "",
                    ])
            
            except Exception as e:
                print(f"❌ Erreur lors du traitement de {pokemon} : {e}")


print(f"Traitement terminé : {len(POKEMON)} Pokémon ajoutés au Pokédex ! ✅")
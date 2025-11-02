from utils import get_page_soup, extract_description, extract_generation, extract_types, extract_weight, extract_height, extract_category, extract_talents, extract_gender, extract_color, extract_base_stats, extract_image_url
import csv

POKEMON = ["Bulbizarre", "Herbizarre", "Florizarre", "Salamèche", "Reptincel", "Dracaufeu", "Carapuce", 
           "Carabaffe", "Tortank", "Chenipan", "Chrysacier", "Papilusion", "Aspicot", "Coconfort", "Dardargnan", 
           "Roucool", "Roucoups", "Roucarnage", "Rattata", "Rattatac", "Piafabec", "Rapasdepic", "Abo", "Arbok", 
           "Pikachu", "Raichu", "Sabelette", "Sablaireau", "Nidoran♀", "Nidorina", "Nidoqueen", "Nidoran♂", "Nidorino",
           "Nidoking", "Mélofée", "Mélodelfe", "Goupix", "Feunard", "Rondoudou", "Grodoudou", "Nosferapti", "Nosferalto",
           "Mystherbe", "Ortide", "Rafflesia", "Paras", "Parasect", "Mimitoss", "Aéromite", "Taupiqueur", "Triopikeur",
           "Miaouss", "Persian", "Psykokwak", "Akwakwak", "Férosinge", "Colossinge", "Caninos", "Arcanin", "Ptitard",
           "Têtarte", "Tartard", "Abra", "Kadabra", "Alakazam", "Machoc", "Machopeur", "Mackogneur", "Chétiflor",
           "Boustiflor", "Empiflor", "Tentacool", "Tentacruel", "Racaillou", "Gravalanch", "Grolem", "Ponyta", "Galopa", "Ramoloss",
           "Flagadoss", "Magnéti", "Magnéton", "Canarticho", "Doduo", "Dodrio", "Otaria", "Lamantine", "Tadmorv", "Grotadmorv",
           "Kokiyas", "Crustabri", "Fantominus", "Spectrum", "Ectoplasma", "Onix", "Soporifik", "Hypnomade", "Krabby", "Krabboss",
           "Voltorbe", "Électrode", "Noeunoeuf", "Noadkoko", "Osselait", "Ossatueur", "Kicklee", "Tygnon", "Excelangue", "Smogo", "Smogogo",
           "Rhinocorne", "Rhinoféros", "Leveinard", "Saquedeneu", "Kangourex", "Hypotrempe", "Hypocéan", "Poissirène", "Poissoroy", "Stari",
           "Staross", "M._Mime", "Insécateur", "Lippoutou", "Élektek", "Magmar", "Scarabrute", "Tauros", "Magicarpe", "Léviator", 
           "Lokhlass", "Métamorph", "Évoli", "Aquali", "Voltali", "Pyroli", "Porygon", "Amonita", "Amonistar", "Kabuto", "Kabutops",
           "Ptéra", "Ronflex", "Artikodin", "Électhor", "Sulfura", "Minidraco", "Draco", "Dracolosse", "Mewtwo", "Mew"]

# Liste des Pokémon à traiter
if __name__ == "__main__":

    # Ouverture du fichier CSV en mode écriture
    with open("data/pokedex1g.csv", mode="w", newline="", encoding="utf-8-sig") as csvfile:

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

                # Affichage console
                # print(f"Types: {', '.join(types) if types else 'Aucun type trouvé'}")
                # print(f"Génération: {generation}")
                # print(f"Poids: {weight}")
                # print(f"Taille: {height}")
                # print(f"Catégorie: {category}")
                # print(f"Talents: {', '.join(talent) if talent else 'Aucune capacité trouvée'}")
                # print(f"Genre: {genre if genre else 'Pokémon Asexué'}")
                # print(f"Couleur: {color if color else 'Couleur non trouvée'}")
                # for stat in ["PV", "Attaque", "Défense", "Attaque Spéciale", "Défense Spéciale", "Vitesse"]:
                #     print(f"{stat} : {stats.get(stat, 'Non trouvé')}")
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
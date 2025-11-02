from utils import get_page_soup, extract_description, extract_generation, extract_types, extract_weight, extract_height, extract_category, extract_talents, extract_gender, extract_color, extract_base_stats, extract_image_url
import csv

POKEMON = ["Germignon", "Macronium", "Méganium", "Héricendre", "Feurisson", "Typhlosion", "Kaiminus", "Crocrodil", "Aligatueur", "Fouinette", "Fouinar", "Hoothoot", "Noarfang", 
            "Coxy", "Coxyclaque", "Mimigal", "Migalos", "Nostenfer", "Loupio", "Lanturn", "Pichu", "Mélo", "Toudoudou", "Togepi", "Togetic", "Natu", "Xatu", "Wattouat", "Lainergie", 
            "Pharamp", "Joliflor", "Marill", "Azumarill", "Simularbre", "Tarpaud", "Granivol", "Floravol", "Cotovol", "Capumain", "Tournegrin", "Héliatronc", "Yanma", "Axoloto", 
            "Maraiste", "Mentali", "Noctali", "Cornèbre", "Roigada", "Feuforêve", "Zarbi", "Qulbutoké", "Girafarig", "Pomdepik", "Foretress", "Insolourdo", "Scorplane", "Steelix", 
            "Snubbull", "Granbull", "Qwilfish", "Cizayox", "Caratroc", "Scarhino", "Farfuret", "Teddiursa", "Ursaring", "Limagma", "Volcaropod", "Marcacrin", "Cochignon", "Corayon", 
            "Rémoraid", "Octillery", "Cadoizo", "Démanta", "Airmure", "Malosse", "Démolosse", "Hyporoi", "Phanpy", "Donphan", "Porygon2", "Cerfrousse", "Queulorior", "Debugant", 
            "Kapoera", "Lippouti", "Élekid", "Magby", "Écrémeuh", "Leuphorie", "Raikou", "Entei", "Suicune", "Embrylex", "Ymphect", "Tyranocif", "Lugia", "Ho-Oh", "Celebi"]

# Liste des Pokémon à traiter
if __name__ == "__main__":

    # Ouverture du fichier CSV en mode écriture
    with open("data/pokedex2g.csv", mode="w", newline="", encoding="utf-8-sig") as csvfile:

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
from src.utils import get_page_soup, extract_description, extract_generation, extract_types, extract_weight, extract_height, extract_category, extract_talents, extract_gender, extract_color, extract_base_stats, extract_image_url
import csv

POKEMON = ["Tortipouss", "Boskara", "Torterra", "Ouisticram", "Chimpenfeu", "Simiabraz", "Tiplouf", "Prinplouf", "Pingoléon", "Étourmi", "Étourvol", "Étouraptor", "Keunotor", "Castorno", 
           "Crikzik", "Mélokrik", "Lixy", "Luxio", "Luxray", "Rozbouton", "Roserade", "Kranidos", "Charkos", "Dinoclier", "Bastiodon", "Cheniti", "Cheniselle", "Papilord", "Apitrini", 
           "Apireine", "Pachirisu", "Mustébouée", "Mustéflott", "Ceribou", "Ceriflor", "Sancoki", "Tritosor", "Capidextre", "Baudrive", "Grodrive", "Laporeille", "Lockpin", "Magirêve", 
           "Corboss", "Chaglam", "Chaffreux", "Korillon", "Moufouette", "Moufflair", "Archéomire", "Archéodong", "Manzaï", "Mime Jr.", "Ptiravi", "Pijako", "Spiritomb", "Griknot", "Carmache", 
           "Carchacrok", "Goinfrex", "Riolu", "Lucario", "Hippopotas", "Hippodocus", "Rapion", "Drascore", "Cradopaud", "Coatox", "Vortente", "Écayon", "Luminéon", "Babimanta", "Blizzi", 
           "Blizzaroi", "Dimoret", "Magnézone", "Coudlangue", "Rhinastoc", "Bouldeneu", "Élekable", "Maganon", "Togekiss", "Yanmega", "Phyllali", "Givrali", "Scorvol", "Mammochon", 
           "Porygon-Z", "Gallame", "Tarinorme", "Noctunoir", "Momartik", "Motisma", "Créhelf", "Créfollet", "Créfadet", "Dialga", "Palkia", "Heatran", "Regigigas", "Giratina", "Cresselia", 
           "Phione", "Manaphy", "Darkrai", "Shaymin", "Arceus"]


# Liste des Pokémon à traiter
if __name__ == "__main__":

    # Ouverture du fichier CSV en mode écriture
    with open("./data/pokedex4g.csv", mode="w", newline="", encoding="utf-8-sig") as csvfile:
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

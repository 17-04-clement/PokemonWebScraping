import csv
import re

from src.utils import (
    get_page_soup,
    extract_pokedex_number,
    extract_description,
    extract_generation,
    extract_types,
    extract_weight,
    extract_height,
    extract_category,
    extract_talents,
    extract_gender,
    extract_color,
    extract_base_stats,
    extract_image_url,
)

POKEMON = [
    # Méga Évolution (Kalos) (6G)
    "Méga-Florizarre", "Méga-Dracaufeu_X", "Méga-Dracaufeu_Y", "Méga-Tortank",
    "Méga-Alakazam", "Méga-Ectoplasma", "Méga-Kangourex", "Méga-Scarabrute",
    "Méga-Léviator", "Méga-Ptéra", "Méga-Mewtwo_X", "Méga-Mewtwo_Y",
    "Méga-Pharamp", "Méga-Cizayox", "Méga-Scarhino", "Méga-Démolosse",
    "Méga-Tyranocif", "Méga-Braségali", "Méga-Gardevoir", "Méga-Mysdibule",
    "Méga-Galeking", "Méga-Charmina", "Méga-Élecsprint", "Méga-Branette",
    "Méga-Absol", "Méga-Carchacrok", "Méga-Lucario", "Méga-Blizzaroi",

    # Méga Évolution (Hoenn ROSA) (3G)
    "Méga-Dardargnan", "Méga-Roucarnage", "Méga-Flagadoss", "Méga-Steelix",
    "Méga-Jungko", "Méga-Laggron", "Méga-Ténéfix", "Méga-Sharpedo",
    "Méga-Camérupt", "Méga-Altaria", "Méga-Oniglali", "Méga-Drattak",
    "Méga-Métalosse", "Méga-Latias", "Méga-Latios", "Méga-Rayquaza",
    "Méga-Lockpin", "Méga-Gallame", "Méga-Nanméouïe", "Méga-Diancie",
    "Primo-Groudon", "Primo-Kyogre",

    # Méga Évolution (Legend ZA (Kalos)) (9G)
    "Méga-Mélodelfe", "Méga-Empiflor", "Méga-Staross", "Méga-Dracolosse",
    "Méga-Méganium", "Méga-Aligatueur", "Méga-Airmure", "Méga-Momartik",
    "Méga-Roitiflam", "Méga-Minotaupe", "Méga-Brutapode", "Méga-Baggaïd",
    "Méga-Ohmassacre", "Méga-Lugulabre", "Méga-Blindépique", "Méga-Goupelin",
    "Méga-Amphinobi", "Méga-Némélios", "Méga-Floette", "Méga-Sepiatroce",
    "Méga-Golgopathe", "Méga-Kravarech", "Méga-Brutalibré", "Méga-Zygarde",
    "Méga-Draïeul", "Méga-Hexadron", "Méga-Raichu_X", "Méga-Raichu_Y",
    "Méga-Éoko", "Méga-Absol_Z", "Méga-Étouraptor", "Méga-Carchacrok_Z",
    "Méga-Lucario_Z", "Méga-Heatran", "Méga-Darkrai", "Méga-Golemastoc",
    "Méga-Mistigrix", "Méga-Crabominable", "Méga-Sarmuraï", "Méga-Magearna",
    "Méga-Zeraora", "Méga-Scovilain", "Méga-Floréclat", "Méga-Nigirigon",
    "Méga-Glaivodo"
]

# Liste des Pokémon à traiter
if __name__ == "__main__":

    # Ouverture du fichier CSV en mode écriture
    with open("./data/pokedex_mega_evolutions.csv", mode="w", newline="", encoding="utf-8-sig") as csvfile:

        # Création du fichier CSV et écriture de l'en-tête
        writer = csv.writer(csvfile)

        writer.writerow([
            "numero_pokedex", "nom", "type1", "type2", "generation", "poids_kg", "taille_m", "categorie",
            "talent1", "talent2", "talent_cache", "ancien_talent", "pct_femelle", "pct_male", "couleur",
            "pv", "attaque", "defense", "attaque_speciale", "defense_speciale", "vitesse",
            "description", "image_url"
        ])

        for pokemon in POKEMON:

            try:

                print(f"Traitement de {pokemon}...")

                soup = get_page_soup(pokemon)

                num_pokedex = extract_pokedex_number(soup)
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

                # Sauvegarde CSV (forme de base uniquement)
                if stats:

                    nom_clean = pokemon.replace("_", " ")
                    
                    # Types (sépare type1 et type2)
                    t1 = types[0].split(",")[0].strip() if types else ""
                    t2 = types[1].split(",")[0].strip() if len(types) > 1 else ""
                    
                    # Génération, Poids et Taille en nombres
                    gen_num = re.search(r'\d+', str(generation))
                    gen_clean = int(gen_num.group()) if gen_num else ""
                    w_clean = weight.lower().replace("kg", "").replace(",", ".").strip() if weight and "non trouvé" not in weight else ""
                    h_clean = height.lower().replace("m", "").replace(",", ".").strip() if height and "non trouvé" not in height else ""
                                        
                    # Talents (sépare talent1, talent2, talent_cache, ancien_talent)
                    normaux = [t.strip() for t in (talent or []) if "(talent caché)" not in t.lower() and "(ancien talent)" not in t.lower()]
                    caches = [t[:t.lower().find("(talent caché)")].strip() for t in (talent or []) if "(talent caché)" in t.lower()]
                    anciens = [t[:t.lower().find("(ancien talent)")].strip() for t in (talent or []) if "(ancien talent)" in t.lower()]

                    tal1 = normaux[0] if len(normaux) > 0 else ""
                    tal2 = normaux[1] if len(normaux) > 1 else ""
                    tal_c = caches[0] if caches else ""
                    tal_ancien = anciens[0] if anciens else ""
                                        
                    # Genre (pourcentages femelle / mâle)
                    pct_f, pct_m = "", ""
                    if genre and "asexué" not in genre.lower() and "non trouvé" not in genre.lower():
                        mf = re.search(r'([\d.,]+)\s*%\s*femelle', genre.lower())
                        mm = re.search(r'([\d.,]+)\s*%\s*m[âa]le', genre.lower())
                        if mf or mm:
                            pct_f = float(mf.group(1).replace(",", ".")) if mf else 0.0
                            pct_m = float(mm.group(1).replace(",", ".")) if mm else 0.0

                    s = stats[0]["stats"]
                    writer.writerow([
                        num_pokedex or "", nom_clean, t1, t2, gen_clean, w_clean, h_clean, category or "",
                        tal1, tal2, tal_c, tal_ancien, pct_f, pct_m, color or "",
                        s.get("PV", ""), s.get("Attaque", ""), s.get("Défense", ""),
                        s.get("Attaque Spéciale", ""), s.get("Défense Spéciale", ""), s.get("Vitesse", ""),
                        description or "", image_url or ""
                    ])
            
            except Exception as e:
                print(f"❌ Erreur lors du traitement de {pokemon} : {e}")  

print(f"Traitement terminé : {len(POKEMON)} Pokémon ajoutés au Pokédex ! ✅")

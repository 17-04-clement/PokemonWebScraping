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

POKEMON = ["Florizarre_Gigamax", "Dracaufeu_Gigamax", "Tortank_Gigamax",
           "Papilusion_Gigamax", "Pikachu_Gigamax", "Miaouss_Gigamax",
           "Mackogneur_Gigamax", "Ectoplasma_Gigamax", "Krabboss_Gigamax",
           "Lokhlass_Gigamax", "Évoli_Gigamax", "Ronflex_Gigamax",
           "Miasmax_Gigamax", "Melmetal_Gigamax", "Gorythmic_Gigamax",
           "Pyrobut_Gigamax", "Lézargus_Gigamax", "Corvaillus_Gigamax",
           "Astronelle_Gigamax", "Torgamord_Gigamax", "Monthracite_Gigamax",
           "Pomdrapi_Gigamax", "Dratatin_Gigamax", "Dunaconda_Gigamax",
           "Salarsen_Gigamax", "Scolocendre_Gigamax", "Sorcilence_Gigamax",
           "Angoliath_Gigamax", "Charmilly_Gigamax", "Pachyradjah_Gigamax",
           "Duralugon_Gigamax", "Shifours_Gigamax", "Éthernatos_Infinimax"
]

if __name__ == "__main__":

    with open("./data/pokedex_gigamax_forms.csv", mode="w", newline="", encoding="utf-8-sig") as csvfile:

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
                nom_espece = pokemon.replace("_Gigamax", "").replace("_Infinimax", "")
                soup_base = get_page_soup(nom_espece)

                num_pokedex = extract_pokedex_number(soup) or extract_pokedex_number(soup_base)
                weight = extract_weight(soup)
                height = extract_height(soup)
                genre = extract_gender(soup) or extract_gender(soup_base)
                color = extract_color(soup)
                if not color or color == "Couleur non trouvée":
                    color = extract_color(soup_base)
                category = extract_category(soup) or extract_category(soup_base)
                description = extract_description(soup)
                generation = extract_generation(soup)
                image_url = extract_image_url(soup)
                types = extract_types(soup) or extract_types(soup_base)
                talent = extract_talents(soup) or extract_talents(soup_base)

                # Stats propres (Éthernatos Infinimax) ou héritées de la forme de base
                _, stats = extract_base_stats(soup)
                if not stats:
                    _, stats = extract_base_stats(soup_base)

                gen_num = re.search(r'\d+', str(generation))
                gen_clean = int(gen_num.group()) if gen_num else 8
                w_clean = "" if (not weight or not re.search(r'\d', weight)) else weight.lower().replace("kg", "").replace(",", ".").strip()
                h_match = re.search(r'[\d.,]+', str(height)) if height else None
                h_clean = h_match.group().replace(",", ".") if h_match else ""

                normaux = [t.strip() for t in (talent or []) if "(talent caché)" not in t.lower() and "(ancien talent)" not in t.lower()]
                caches = [t[:t.lower().find("(talent caché)")].strip() for t in (talent or []) if "(talent caché)" in t.lower()]
                anciens = [t[:t.lower().find("(ancien talent)")].strip() for t in (talent or []) if "(ancien talent)" in t.lower()]

                tal1 = normaux[0] if len(normaux) > 0 else ""
                tal2 = normaux[1] if len(normaux) > 1 else ""
                tal_c = caches[0] if caches else ""
                tal_ancien = anciens[0] if anciens else ""

                pct_f, pct_m = "", ""
                if genre and "asexué" not in genre.lower() and "non trouvé" not in genre.lower():

                    mf = re.search(r'([\d.,]+)\s*%\s*femelle', genre.lower())
                    mm = re.search(r'([\d.,]+)\s*%\s*m[âa]le', genre.lower())

                    if mf or mm:
                        pct_f = float(mf.group(1).replace(",", ".")) if mf else 0.0
                        pct_m = float(mm.group(1).replace(",", ".")) if mm else 0.0

                s = stats[0]["stats"] if stats else {}

                # Cas particulier : Shifours Gigamax possède 2 styles sur la même page
                if pokemon == "Shifours_Gigamax":

                    img_pf, img_mp = image_url, ""

                    for img in soup.find_all("img", src=True):

                        src = img["src"]

                        if "Mille_Poings" in src and "/images/thumb/" in src:
                            img_mp = re.sub(r'/\d+px-', '/250px-', ("https:" + src) if src.startswith("//") else ("https://pokepedia.fr" + src))
                        elif "Poing_Final" in src and "/images/thumb/" in src:
                            img_pf = re.sub(r'/\d+px-', '/250px-', ("https:" + src) if src.startswith("//") else ("https://pokepedia.fr" + src))

                    variantes = [
                        ("Shifours Gigamax (Style Poing Final)", "Combat", "Ténèbres", "29.0", img_pf),
                        ("Shifours Gigamax (Style Mille Poings)", "Combat", "Eau", "26.0", img_mp or img_pf),
                    ]

                    for nom_v, t1_v, t2_v, h_v, img_v in variantes:

                        writer.writerow([
                            num_pokedex or "", nom_v, t1_v, t2_v, gen_clean, w_clean, h_v, category or "",
                            tal1, tal2, tal_c, tal_ancien, pct_f, pct_m, color or "",
                            s.get("PV", ""), s.get("Attaque", ""), s.get("Défense", ""),
                            s.get("Attaque Spéciale", ""), s.get("Défense Spéciale", ""), s.get("Vitesse", ""),
                            description or "", img_v or ""
                        ])
                else:
                    nom_clean = pokemon.replace("_", " ")
                    t1 = types[0].split(",")[0].strip() if types else ""
                    t2 = types[1].split(",")[0].strip() if len(types) > 1 else ""

                    writer.writerow([
                        num_pokedex or "", nom_clean, t1, t2, gen_clean, w_clean, h_clean, category or "",
                        tal1, tal2, tal_c, tal_ancien, pct_f, pct_m, color or "",
                        s.get("PV", ""), s.get("Attaque", ""), s.get("Défense", ""),
                        s.get("Attaque Spéciale", ""), s.get("Défense Spéciale", ""), s.get("Vitesse", ""),
                        description or "", image_url or ""
                    ])

            except Exception as e:
                print(f"❌ Erreur lors du traitement de {pokemon} : {e}")

    print("Extraction des formes Gigamax terminée ! ✅")

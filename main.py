import argparse

from src.pokemon_lists import POKEDEX_SOURCES

from db import insert_all

from src.utils import (
    get_page_soup,
    extract_standard_pokemon,
    extract_alternative_forms,
    extract_gigamax_pokemon,
    save_to_csv,
)

def run_scrapers(cibles=None):

    sources = cibles if cibles else POKEDEX_SOURCES.keys()

    for key in sources:

        if key not in POKEDEX_SOURCES:
            print(f"⚠️ Source inconnue : {key}")
            continue

        config = POKEDEX_SOURCES[key]
        mode = config["mode"]
        rows = []

        print(f"\n🚀 Scraping [{key}] ({len(config['pokemon'])} entrées)...")

        for pokemon in config["pokemon"]:

            try:

                print(f"Traitement de {pokemon}...")

                soup = get_page_soup(pokemon)

                if mode == "alternative":
                    rows.extend(extract_alternative_forms(soup, pokemon))

                elif mode == "gigamax":
                    rows.extend(extract_gigamax_pokemon(soup, pokemon))

                else:
                    data = extract_standard_pokemon(soup, pokemon)

                    if data:
                        rows.append(data)

            except Exception as e:
                print(f"❌ Erreur lors du traitement de {pokemon} : {e}")

        save_to_csv(config["csv"], rows)

        print(f"✅ [{key}] terminé : {len(rows)} lignes sauvegardées dans {config['csv']}")

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Pokédex Web Scraping & PostgreSQL")

    parser.add_argument("--scrape", action="store_true", help="Lance le scraping vers CSV")
    parser.add_argument("--only", nargs="+", help="Scrape uniquement certaines clés (ex: --only 1g mega)")
    parser.add_argument("--db", action="store_true", help="Importe les CSV dans PostgreSQL")

    args = parser.parse_args()

    if args.only:
        run_scrapers(args.only)
    elif args.scrape:
        run_scrapers()
    elif args.db:
        insert_all.run()
    else:
        run_scrapers()
        insert_all.run()

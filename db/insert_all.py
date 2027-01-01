from db.database import init_database, insert_csv_to_pokemon
from src.pokemon_lists import CSV_SOURCES
from src.utils import export_merged_csv

def run():

    init_database()

    total = 0

    for csv_path, categorie_forme in CSV_SOURCES:
        total += insert_csv_to_pokemon(csv_path, categorie_forme)

    export_merged_csv()

    print(f"\n✅ Importation terminée : {total} entrées insérées dans la table unique 'pokemon' ! Gotta catch 'em all 🐾")

if __name__ == "__main__":
    run()

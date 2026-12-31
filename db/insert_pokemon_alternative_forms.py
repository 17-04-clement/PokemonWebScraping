import psycopg2
import csv
import sys
import os
from dotenv import load_dotenv

load_dotenv(override=True) # Charge les variables depuis .env

DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST')
DB_NAME = os.getenv('DB_NAME')
DB_PORT = os.getenv('DB_PORT')

def create_pokemon_table(cursor):

    # Supprime la table si elle existe
    cursor.execute("""DROP TABLE IF EXISTS pokemon_alternative_forms CASCADE""")

    # Crée la nouvelle table
    cursor.execute("""
        CREATE TABLE pokemon_alternative_forms (
            id SERIAL PRIMARY KEY UNIQUE,
            numero_pokedex INTEGER,
            nom TEXT NOT NULL,
            type1 TEXT,
            type2 TEXT,
            generation INTEGER,
            poids_kg FLOAT,
            taille_m FLOAT,
            categorie TEXT,
            talent1 TEXT,
            talent2 TEXT,
            talent_cache TEXT,
            ancien_talent TEXT,
            pct_femelle FLOAT,
            pct_male FLOAT,
            couleur TEXT,
            pv INTEGER,
            attaque INTEGER,
            defense INTEGER,
            attaque_speciale INTEGER,
            defense_speciale INTEGER,
            vitesse INTEGER,
            description TEXT,
            image_url TEXT
        )
    """)

    print("✨ Table pokemon_alternative_forms créée avec succès!")

def main(csv_file):

    conn = psycopg2.connect(
        dbname = DB_NAME,
        user = DB_USER,
        password = DB_PASSWORD,
        host = DB_HOST,
        port = DB_PORT
    )

    cur = conn.cursor()

    create_pokemon_table(cur)
    
    print(f"📝 Lecture du fichier {csv_file}...")

    with open(csv_file, encoding="utf-8-sig") as csvfile:

        reader = csv.reader(csvfile)

        next(reader)  # Skip l'en-tête

        for row in reader:

            # Convertit chaque cellule vide "" en None (NULL en SQL)
            values = [val if val != "" else None for val in row]

            print(f"Insertion de {values[1]}...") # Affiche le nom du Pokémon en cours d'insertion

            try:

                cur.execute("""
                    INSERT INTO pokemon_alternative_forms (
                        numero_pokedex, nom, type1, type2, generation, poids_kg, taille_m, categorie,
                        talent1, talent2, talent_cache, ancien_talent, pct_femelle, pct_male, couleur,
                        pv, attaque, defense, attaque_speciale, defense_speciale, vitesse,
                        description, image_url
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, values)

            except Exception as e:
                print(f"⚠️ Erreur pour le Pokémon {values[1]} : {e}")

    print("✅ Tous les Pokémon ont été insérés avec succès ! Gotta catch 'em all 🐾")

    conn.commit()

    cur.close()
    conn.close()

if __name__ == "__main__":

    if len(sys.argv) != 2:

        print("❌ Usage: python ./db/insert_pokemon_alternative_forms.py ./data/pokedex_alternative_forms.csv")

        sys.exit(1)

    csv_file = sys.argv[1]

    main(csv_file)

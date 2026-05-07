import psycopg2
import csv
import sys
import os
from dotenv import load_dotenv

load_dotenv(override=True)  # charge les variables depuis .env

DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST')
DB_NAME = os.getenv('DB_NAME')
DB_PORT = os.getenv('DB_PORT')

def create_pokemon_table(cursor):
    # Supprime la table si elle existe
    cursor.execute("""
        DROP TABLE IF EXISTS pokemon1G CASCADE
    """)
    
    # Crée la nouvelle table
    cursor.execute("""
        CREATE TABLE pokemon1G (
            id SERIAL PRIMARY KEY,
            nom TEXT NOT NULL,
            types TEXT,
            generation TEXT,
            poids TEXT,
            taille TEXT,
            categorie TEXT,
            talents TEXT,
            genre TEXT,
            couleur TEXT,
            pv TEXT,
            attaque TEXT,
            defense TEXT,
            attaque_speciale TEXT,
            defense_speciale TEXT,
            vitesse TEXT,
            description TEXT,
            image_url TEXT
        )
    """)
    print("✨ Table pokemon créée avec succès!")

def main(csv_file):

    conn = psycopg2.connect(
        dbname = DB_NAME,
        user = DB_USER,
        password = DB_PASSWORD,
        host = DB_HOST,
        port = DB_PORT
    )

    cur = conn.cursor()
    
    # Recrée la table
    create_pokemon_table(cur)
    
    print(f"📝 Lecture du fichier {csv_file}...")
    with open(csv_file, encoding="utf-8-sig") as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip l'en-tête
        for row in reader:
            row = [val if val != "" else None for val in row]
            print(f"Insertion de {row[0]}...")  # Affiche le nom du Pokémon en cours d'insertion
            try:
                cur.execute("""
                    INSERT INTO pokemon1G (
                        nom, types, generation, poids, taille, categorie, talents, genre, couleur, pv, attaque, defense, attaque_speciale, defense_speciale, vitesse, description, image_url
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, row)
            except Exception as e:
                print(f"⚠️ Erreur pour le Pokémon {row[1]} : {e}")

    print("✅ Tous les Pokémon ont été insérés avec succès ! Gotta catch 'em all 🐾")
    conn.commit()
    cur.close()
    conn.close()

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("❌ Usage: python insert_pokemon1G.py chemin/vers/pokedex1.csv")
        sys.exit(1)
    
    print(os.getenv('DB_HOST'))

    csv_file = sys.argv[1]
    main(csv_file)
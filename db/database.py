import os
import csv
import psycopg2
from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "pokedex"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
    )

def init_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS pokemon CASCADE;")
    cursor.execute("""
        CREATE TABLE pokemon (
            id SERIAL PRIMARY KEY,
            numero_pokedex INTEGER NOT NULL,
            nom VARCHAR(100) NOT NULL,
            categorie_forme VARCHAR(30) NOT NULL,
            type1 VARCHAR(30),
            type2 VARCHAR(30),
            generation INTEGER,
            poids_kg NUMERIC(6, 2),
            taille_m NUMERIC(6, 2),
            categorie VARCHAR(100),
            talent1 VARCHAR(50),
            talent2 VARCHAR(50),
            talent_cache VARCHAR(50),
            ancien_talent VARCHAR(50),
            pct_femelle NUMERIC(5, 2),
            pct_male NUMERIC(5, 2),
            couleur VARCHAR(30),
            pv INTEGER,
            attaque INTEGER,
            defense INTEGER,
            attaque_speciale INTEGER,
            defense_speciale INTEGER,
            vitesse INTEGER,
            description TEXT,
            image_url TEXT,
            UNIQUE (numero_pokedex, nom)
        );
    """)

    conn.commit()
    cursor.close()
    conn.close()

    print("✨ Table unique 'pokemon' créée avec succès !")

def insert_csv_to_pokemon(relative_csv_path, categorie_forme):

    filepath = os.path.join(PROJECT_ROOT, relative_csv_path.lstrip("./\\"))

    if not os.path.exists(filepath):
        print(f"⚠️ Fichier introuvable : {filepath}")
        return 0

    conn = get_connection()
    cursor = conn.cursor()
    inserted = 0

    def to_num(val, cast_type):

        if val is None or str(val).strip() == "":
            return None

        return cast_type(val)

    with open(filepath, mode="r", encoding="utf-8-sig") as f:

        reader = csv.DictReader(f)

        for row in reader:

            try:

                cursor.execute("""
                    INSERT INTO pokemon (
                        numero_pokedex, nom, categorie_forme, type1, type2, generation, poids_kg, taille_m, categorie,
                        talent1, talent2, talent_cache, ancien_talent, pct_femelle, pct_male, couleur,
                        pv, attaque, defense, attaque_speciale, defense_speciale, vitesse,
                        description, image_url
                    ) VALUES (
                        %s, %s, %s, %s, %s, %s, %s, %s, %s,
                        %s, %s, %s, %s, %s, %s, %s,
                        %s, %s, %s, %s, %s, %s,
                        %s, %s
                    )
                """, (
                    to_num(row["numero_pokedex"], int),
                    row["nom"],
                    categorie_forme,
                    row["type1"] or None,
                    row["type2"] or None,
                    to_num(row["generation"], int),
                    to_num(row["poids_kg"], float),
                    to_num(row["taille_m"], float),
                    row["categorie"] or None,
                    row["talent1"] or None,
                    row["talent2"] or None,
                    row["talent_cache"] or None,
                    row["ancien_talent"] or None,
                    to_num(row["pct_femelle"], float),
                    to_num(row["pct_male"], float),
                    row["couleur"] or None,
                    to_num(row["pv"], int),
                    to_num(row["attaque"], int),
                    to_num(row["defense"], int),
                    to_num(row["attaque_speciale"], int),
                    to_num(row["defense_speciale"], int),
                    to_num(row["vitesse"], int),
                    row["description"] or None,
                    row["image_url"] or None,
                ))

                inserted += 1

            except Exception as e:
                conn.rollback()
                print(f"⚠️ Erreur pour {row.get('nom')} ({categorie_forme}) : {e}")

    conn.commit()
    cursor.close()
    conn.close()

    print(f"📥 {inserted} lignes insérées depuis {relative_csv_path} ({categorie_forme})")

    return inserted

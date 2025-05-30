import psycopg2
import csv

conn = psycopg2.connect(
    dbname="clemdb",
    user="clem",
    password="pass",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

with open("data/pokedex.csv", encoding="utf-8-sig") as csvfile:
    reader = csv.reader(csvfile)
    next(reader)  # Skip l'en-tête
    for row in reader:
        row = [val if val != "" else None for val in row]
        print(f"Insertion de {row[0]}...")  # Affiche le nom du Pokémon en cours d'insertion
        try:
            cur.execute("""
                INSERT INTO pokemon (
                    nom, types, generation, poids, taille, categorie, talents, genre, couleur, pv, attaque, defense, attaque_speciale, defense_speciale, vitesse, description, image_url
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, row)
        except Exception as e:
            print(f"Erreur pour la ligne {row[0]} : {e}")

    print("✅ Tous les Pokémon ont été insérés avec succès ! Gotta catch 'em all 🐾")

conn.commit()
cur.close()
conn.close()
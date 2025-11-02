![Python](https://img.shields.io/badge/Python-3.12-blue.svg)
![Scraping](https://img.shields.io/badge/Web%20Scraping-BeautifulSoup-success)
![Database](https://img.shields.io/badge/PostgreSQL-Docker-informational)
![Status](https://img.shields.io/badge/Progress-Gen%204%20on%20going-yellow)
![Python](https://img.shields.io/badge/Python-3.12-blue.svg)
![Scraping](https://img.shields.io/badge/Web%20Scraping-BeautifulSoup-success)
![Database](https://img.shields.io/badge/PostgreSQL-Docker-informational)
![Status](https://img.shields.io/badge/Progress-Gen%204%20on%20going-yellow)

# 🐾 Projet Pokédex – Pokémon (Utilisation du site Poképédia avec PostgreSQL)

Bienvenue dans mon projet personnel autour des Pokémon !  
Ici, pas de combat d'arène (quoique...), mais de la **donnée**, de la **base de données**, du **scraping**, et surtout… de la **passion**. 😎

## 📋 Prérequis

- Python 3.12 ou supérieur
- Docker Desktop
- Un éditeur de code (VS Code recommandé)
- Une connexion internet stable (pour le scraping)

## 📁 Arborescence du projet (proposition)

```
PokemonHTML/
├── data/
│   ├── pokedex1g.csv
│   ├── pokedex2g.csv
│   └── pokedex3g.csv
├── src/
│   ├── mains/
│   │   ├── main1.py
│   │   ├── main2.py
│   │   └── main3.py
│   └── utils.py
├── db/
│   ├── insert_pokemon_1g.py
│   ├── insert_pokemon_2g.py
│   └── insert_pokemon_3g.py
├── project_info/
│   ├── requirements.txt
│   └── LICENSE
├── .gitignore
└── README.md
```
- Récupérer des informations des Pokémon via **web scraping** (depuis Poképédia).
- Structurer les données sous forme de fichier CSV.
- Insérer ces données dans une **base PostgreSQL** (via Docker).
- Créer un socle de données exploitable pour des projets futurs 🔥

- ### Mise à jour :
    - Récupérer les 151 Pokémon de la 1ère Génération (Fait le 01/05/2025)
    - Récupérer les 100 Pokémon de la 2ème Génération (Fait Le 01/09/2025)
    - Récupérer les 135 Pokémon de la 3ème Génération (Fait le 01/11/2025)
    - à venir pour le reste...

---

## 💾 Technologies utilisées et installé :

- **Python 3.12**
- **psycopg2** (pour la connexion à PostgreSQL)
- **csv**, **requests**, **BeautifulSoup** (pour le scraping et le traitement de données)
- **Docker** (pour la base PostgreSQL en local)

---

## 🐍 Installation des dépendances

Dans l'environnement virtuel ou global :

```bash
pip install -r requierement.txt
```

---

## 🐋 Configuration Docker

Pour lancer la base PostgreSQL :

```bash
docker run --name pokemon-db \
  -e POSTGRES_USER=votre_user \
  -e POSTGRES_PASSWORD=votre_password \
  -e POSTGRES_DB=pokemon \
  -p 5432:5432 \
  -d postgres:latest
```

Pour vérifier que le conteneur est bien lancé :

```bash
docker ps
```

---

## 📊 Structure des données

Les fichiers CSV contiennent les informations suivantes pour chaque Pokémon :
- Numéro du Pokédex
- Nom
- Type(s)
- Stats (PV, Attaque, Défense, etc.)
- Talents
- Et bien d'autres informations...

Exemple de ligne du fichier CSV :
```csv
Pikachu,Électrik,Génération 1,6.0 kg,0.4 m,Pokémon Souris,"Statik, Paratonnerre (talent caché)",50 % femelle ; 50 % mâle,Jaune,35,55,40,50,50,90,"Pikachu (anglais : Pikachu ; japonais : ピカチュウ Pikachu[1]) est un Pokémon Souris de type Électrik apparu dès la première génération. En tant que partenaire de Sacha, héros du dessin animé tiré du jeu, il est le plus célèbre des Pokémon et la mascotte officielle de la licence.",https://www.pokepedia.fr/images/thumb/e/e7/Pikachu-RFVF.png/250px-Pikachu-RFVF.png

```

---

## 🚀 Comment lancer le projet

1. Générer les fichiers CSV (dans l'ordre recommandé) :

```bash
# Générer les fichiers CSV (scraping)
python src/mains/main1.py    # Génère les données de la 1G
python src/mains/main2.py    # Génère les données de la 2G
python src/mains/main3.py    # Génère les données de la 3G
```

2. Vérifier que la base PostgreSQL est lancée (voir section Docker)

3. Insérer les données dans PostgreSQL :

```bash
# Insérer les données dans PostgreSQL (exemples)
python db/insert_pokemon_1g.py data/pokedex1g.csv
python db/insert_pokemon_2g.py data/pokedex2g.csv
python db/insert_pokemon_3g.py data/pokedex3g.csv
```

⚠️ **Important** :
- Assurez-vous que la base PostgreSQL Docker est bien lancée et accessible au localhost:5432
- Respectez les temps d'attente entre les requêtes de scraping pour ne pas surcharger le site source

---

## 👥 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
1. Fork le projet
2. Créer une branche pour votre fonctionnalité
3. Commit vos changements
4. Push sur votre fork
5. Ouvrir une Pull Request

---

## 💼 Notes : 

Les données collectées proviennent de Poképédia. 
Ce projet est uniquement éducatif et ne vise aucune exploitation commerciale.

---

## 📜 License

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

---
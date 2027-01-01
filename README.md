![Python](https://img.shields.io/badge/Python-3.14-blue.svg)
![Scraping](https://img.shields.io/badge/Web%20Scraping-BeautifulSoup-success)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-blue.svg)
![Docker](https://img.shields.io/badge/Docker-Compose-blue.svg)
![pgAdmin](https://img.shields.io/badge/pgAdmin-4-informational.svg)

# 🐾 Projet Pokemon Web Scraping (Utilisation du site Poképédia avec PostgreSQL)

Bienvenue dans mon projet personnel autour des Pokémon !  
Ici, pas de combat d'arène (quoique...), mais de la **donnée**, de la **base de données**, du **scraping**, et surtout… de la **passion**. 😎

Le projet extrait automatiquement l'ensemble des **Pokémon et autre formes** (1288 actuellement dans ce projet) depuis **Poképédia** (générations 1G à 9G, formes alternatives, régionales, Méga-Évolutions et Gigamax), les nettoie en fichiers CSV normalisés, puis les centralise dans une table unique **PostgreSQL** ainsi que dans un fichier CSV consolidé (pokedex_complet.csv).

---

## 📋 Prérequis

- **Python 3.14** ou supérieur
- **Docker Desktop** (avec Docker Compose)
- Un éditeur de code (VS Code recommandé)
- Une connexion internet stable (pour le scraping)

---

## 📁 Arborescence du projet

```text
PokemonWebScraping/
│
├── .venv/                           # Environnement virtuel (ignoré par Git)
├── .vscode/                         # Configuration éditeur (ignoré par Git)
│
├── data/                            # Données extraites au format CSV (13 fichiers)
│   ├── pokedex1g.csv
│   ├── pokedex2g.csv
│   ├── pokedex3g.csv
│   ├── pokedex4g.csv
│   ├── pokedex5g.csv
│   ├── pokedex6g.csv
│   ├── pokedex7g.csv
│   ├── pokedex8g.csv
│   ├── pokedex9g.csv
│   ├── pokedex_alternative_forms.csv
│   ├── pokedex_gigamax_forms.csv
│   ├── pokedex_mega_evolutions.csv
│   ├── pokedex_regional_forms.csv
│   └── pokedex_complet.csv          # CSV complet (1288 entrées)
│
├── db/                              # Gestion de la base PostgreSQL
│   ├── __init__.py
│   ├── database.py                  # Création de la table unique 'pokemon' et insertion
│   └── insert_all.py                # Importation automatique des 13 CSV en base
│
├── src/                             # Code source du scraper
│   ├── __init__.py
│   ├── pokemon_lists.py             # Listes centralisées des 1 287 Pokémon et formes
│   └── utils.py                     # Fonctions d'extraction HTML, nettoyage et export CSV
│
├── main.py                          # Point d'entrée unique (Scraping + Base de données)
├── .env                             # Variables d'environnement (ignoré par Git)
├── .env.example
├── .gitignore
├── docker-compose.yml               # Orchestration PostgreSQL + pgAdmin
├── LICENSE
├── README.md
└── requirements.txt
```

---

## 🧪 Objectifs du projet

- Récupérer les informations des Pokémon via **web scraping** (depuis Poképédia).
- Normaliser les données sous forme de **13 fichiers CSV** partageant strictement les mêmes **23 colonnes**, plus un fichier global pokedex_complet.csv (**1 288 entrées**).
- Centraliser les **1 288 entrées** dans une **table PostgreSQL unique (pokemon)** différenciée par categorie_forme (Normal, Alternative, Régionale, Méga-Évolution, Gigamax).
- Disposer d'un socle relationnel propre pour l'analyse de données (SQL, Data Analysis / Data Engineering).

### 📅 Avancement (Mises à jour)

- ✅ **1ère Génération** (151 Pokémon) — 01/05/2025
- ✅ **2ème Génération** (100 Pokémon) — 01/09/2025
- ✅ **3ème Génération** (135 Pokémon) — 01/11/2025
- ✅ **4ème Génération** (107 Pokémon) — 28/12/2026
- ✅ **5ème Génération** (156 Pokémon) — 28/12/2026
- ✅ **6ème Génération** (72 Pokémon) — 28/12/2026
- ✅ **7ème Génération** (88 Pokémon) — 29/12/2026
- ✅ **8ème Génération** (96 Pokémon) — 29/12/2026
- ✅ **9ème Génération** (120 Pokémon) — 29/12/2026
- ✅ **Formes alternatives** (79 formes : Morphéo, Deoxys, Motisma, Arceus, Silvallié, Météno, Ogerpon, Terapagos...) — *30/12/2026*
- ✅ **Formes régionales** (55 formes : Alola, Galar, Hisui, Paldea) — *31/12/2026*
- ✅ **Méga-Évolutions & Primo-Résurgences** (95 formes : Kalos, Hoenn & Légendes Pokémon : Z-A) — *31/12/2026*
- ✅ **Formes Gigamax & Infinimax** (34 formes) — *1/01/2027*
- ✅ **Fichier CSV unifié (pokedex_complet.csv) & table PostgreSQL** unique (1 288 entrées) — 01/01/2027

---

## 💾 Technologies et bibliothèques utilisées

### Langage & Infrastructure

* **Python 3.14** : Langage principal du projet.
* **Docker & Docker Compose** : Conteneurisation de la base de données PostgreSQL et de l'interface pgAdmin.
* **PostgreSQL 17 & pgAdmin 4** : Stockage relationnel et administration visuelle des données.

### Bibliothèques externes

* **psycopg2** : Connexion et exécution de requêtes avec la base de données PostgreSQL.
* **requests** : Envoi de requêtes HTTP pour récupérer les pages web.
* **BeautifulSoup (`bs4`)** : Parsing HTML et extraction des données (web scraping).
* **python-dotenv** : Gestion des variables d'environnement via un fichier `.env`.

### Modules natifs (Bibliothèque standard)

* **Manipulation de données** : `csv`, `re`, `urllib.parse.unquote`.
* **Système et exécution** : `os`, `argparse`, `time`, `random`.

---

## 🐍 Installation des dépendances

Dans votre environnement virtuel (`.venv`) ou global :

```bash
pip install -r requirements.txt
```

---

## 🐋 Configuration Docker & Environnement

1. Dupliquez le fichier `.env.example` en `.env` à la racine du projet et renseignez vos propres identifiants (PostgreSQL et pgAdmin) :

```bash
cp .env.example .env
```

2. Lancez les conteneurs **PostgreSQL** et **pgAdmin** via Docker Compose :

```bash
docker compose up -d
```

3. Vérifiez que les deux conteneurs (`postgres_pokemon` et `pgadmin_pokemon`) sont bien démarrés :

```bash
docker ps
```

4. *(Optionnel)* **Accéder à pgAdmin** :
    - Ouvrez [http://localhost:5050](http://localhost:5050) dans votre navigateur et connectez-vous avec `PGADMIN_EMAIL` et `PGADMIN_PASSWORD`.
    - Ajoutez un nouveau serveur (**Add New Server**) avec les paramètres de connexion suivants :
      - **Host name/address** : `postgres` *(nom du service Docker)*
      - **Port** : `5432`
      - **Maintenance database / Username / Password** : les valeurs définies dans votre `.env`.

---

## 📊 Structure des données

Les fichiers CSV contiennent les colonnes suivantes (dans l'ordre) pour chaque Pokémon :

1. **Numéro du Pokédex** (`numero_pokedex`)
2. **Nom** (`nom`)
3. **Type(s)** (`type1`, `type2`)
4. **Génération** (`generation`)
5. **Poids en kg** (`poids_kg`)
6. **Taille en m** (`taille_m`)
7. **Catégorie** (`categorie`)
8. **Talents** (`talent1`, `talent2`, `talent_cache`, `ancien_talent`)
9. **Répartition par sexe** (`pct_femelle`, `pct_male` — vide si asexué)
10. **Couleur** (`couleur`)
11. **Statistiques de base** (`pv`, `attaque`, `defense`, `attaque_speciale`, `defense_speciale`, `vitesse`)
12. **Description** (`description`)
13. **Image du Pokémon** (`image_url`)

Dans PostgreSQL (table pokemon) ainsi que dans pokedex_complet.csv, la colonne categorie_forme (Normal, Alternative, Régionale, Méga-Évolution, Gigamax) est ajoutée juste après nom (et PostgreSQL génère automatiquement un identifiant unique id).

### Exemple de ligne du fichier CSV

```csv
25,Pikachu,Électrik,,1,6.0,0.4,Pokémon Souris,Statik,,Paratonnerre,,50.0,50.0,Jaune,35,55,40,50,50,90,"Pikachu (anglais : Pikachu ; japonais : ピカチュウ Pikachu) est un Pokémon Souris de type Électrik apparu dès la première génération. En tant que partenaire de Sacha, héros du dessin animé tiré du jeu, il est le plus célèbre des Pokémon et la mascotte officielle de la licence.",https://pokepedia.fr/images/thumb/e/e7/Pikachu-RFVF.png/250px-Pikachu-RFVF.png
```

---

## 🚀 Comment lancer le projet

Toutes les opérations se pilotent directement depuis la racine du projet via **main.py** :

### 1. Exécuter tout le pipeline (Scraping complet + Insertion PostgreSQL)

```bash
python main.py
```

> ⚠️ **Important** : Ceci prend assez de temps à se faire... (40-50 minutes) mais c'est le prix de la politesse envers les serveurs de Poképédia !

### 2. Importer uniquement les CSV existants dans PostgreSQL

```bash
python main.py --db
```

### 3. Lancer uniquement le scraping vers CSV

```bash
python main.py --scrape
```

### 4. Re-scraper uniquement certaines catégories ciblées

Clés disponibles : 1g, 2g, 3g, 4g, 5g, 6g, 7g, 8g, 9g, alternative, regional, mega, gigamax.

```bash
python main.py --only 4g gigamax  # Ici par exemple on scrape que les pokémon de la 4g et les formes pokémon Gigamax.
```

> ⚠️ **Important** :
> - Vérifiez que la base PostgreSQL est accessible sur `localhost:5432`.
> - Respectez les temps d'attente intégrés entre les requêtes de scraping pour ne pas surcharger les serveurs de Poképédia.

---

## 👥 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :

1. **Fork** le projet
2. Créer une branche pour votre fonctionnalité (`git checkout -b feature/ma-fonctionnalite`)
3. **Commit** vos changements (`git commit -m 'Ajout de la 1G'`)
4. **Push** sur votre branche (`git push origin feature/ma-fonctionnalite`)
5. Ouvrir une **Pull Request**

---

## 💼 Notes

Les données collectées proviennent de [Poképédia](https://www.pokepedia.fr/).  
Ce projet est uniquement éducatif, personnel et destiné à l'exploration de données ; il ne vise aucune exploitation commerciale.

---

## 📜 Licence

Ce projet est sous licence **MIT**. Voir le fichier `LICENSE` pour plus de détails.

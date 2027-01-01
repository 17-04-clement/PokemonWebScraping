![Python](https://img.shields.io/badge/Python-3.14-blue.svg)
![Scraping](https://img.shields.io/badge/Web%20Scraping-BeautifulSoup-success)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-blue.svg)
![Docker](https://img.shields.io/badge/Docker-Compose-blue.svg)
![pgAdmin](https://img.shields.io/badge/pgAdmin-4-informational.svg)

# 🐾 Projet Pokemon Web Scraping (Utilisation du site Poképédia avec PostgreSQL)

Bienvenue dans mon projet personnel autour des Pokémon !  
Ici, pas de combat d'arène (quoique...), mais de la **donnée**, de la **base de données**, du **scraping**, et surtout… de la **passion**. 😎

---

## 📋 Prérequis

- **Python 3.14** ou supérieur
- **Docker Desktop** (avec Docker Compose)
- Un éditeur de code (VS Code recommandé)
- Une connexion internet stable (pour le scraping)

---

## 📁 Arborescence du projet

```text
📁 PokemonWebScraping
│
├── .venv/               # Environnement virtuel (ignoré par Git)
├── .vscode/             # Configuration éditeur (ignoré par Git)
│
├── data/                # Données extraites au format CSV
│   │
│   ├── pokedex_alternative_forms.py
│   ├── pokedex_gigamax_forms.py
│   ├── pokedex_mega_evolutions.py
│   ├── pokedex_regional_formes.csv
│   ├── pokedex1g.csv
│   ├── pokedex2g.csv
│   ├── pokedex3g.csv
│   ├── pokedex4g.csv
│   ├── pokedex5g.csv
│   ├── pokedex6g.csv
│   ├── pokedex7g.csv
│   ├── pokedex8g.csv
│   └── pokedex9g.csv
│
├── db/                  # Scripts d'insertion en base de données
│   │
│   ├── insert_pokemon_alternative_forms.py
│   ├── insert_pokemon_gigamax_forms.py
│   ├── insert_pokemon_mega_evolutions.py
│   ├── insert_pokemon_regional_forms.py
│   ├── insert_pokemon1G.py
│   ├── insert_pokemon2G.py
│   ├── insert_pokemon3G.py
│   ├── insert_pokemon4G.py
│   ├── insert_pokemon5G.py
│   ├── insert_pokemon6G.py
│   ├── insert_pokemon7G.py
│   ├── insert_pokemon8G.py
│   └── insert_pokemon9G.py
│
├── src/                 # Code source du scraper
│   │
│   ├── mains/
│   │   │
│   │   ├── __init__.py
│   │   ├── main_alternative_forms.py
│   │   ├── main_gigamax_forms.py
│   │   ├── main_mega_evolutions.py
│   │   ├── main_regional_forms.py
│   │   ├── main1.py
│   │   ├── main2.py
│   │   ├── main3.py
│   │   ├── main4.py
│   │   ├── main5.py
│   │   ├── main6.py
│   │   ├── main7.py
│   │   ├── main8.py
│   │   └── main9.py
│   │
│   ├── __init__.py
│   └── utils.py
│
├── .env                 # Variables d'environnement (ignoré par Git)
├── .env.example
├── .gitignore
├── docker-compose.yml   # Orchestration PostgreSQL + pgAdmin
├── LICENSE
├── README.md
└── requirements.txt
```

---

## 🧪 Objectifs du projet

- Récupérer les informations des Pokémon via **web scraping** (depuis Poképédia).
- Structurer les données sous forme de fichiers CSV.
- Insérer ces données dans une **base PostgreSQL** (via Docker).
- Créer un socle de données exploitable pour faire de l'exploration de données (Data Analysis / Big Data).

### 📅 Avancement (Mises à jour)

- ✅ **1ère Génération** (151 Pokémon) — *01/05/2025*
- ✅ **2ème Génération** (100 Pokémon) — *01/09/2025*
- ✅ **3ème Génération** (135 Pokémon) — *01/11/2025*
- ✅ **4ème Génération** (107 Pokémon) — *28/12/2026*
- ✅ **5ème Génération** (156 Pokémon) — *28/12/2026*
- ✅ **6ème Génération** (72 Pokémon) — *28/12/2026*
- ✅ **7ème Génération** (88 Pokémon) — *29/12/2026*
- ✅ **8ème Génération** (88 Pokémon) — *29/12/2026*
- ✅ **9ème Génération** (88 Pokémon) — *29/12/2026*
- ✅ **Liste des formes (alternatives) de Pokémon** — *30/12/2026*
- ✅ **Liste des formes régionals (Alola, Galar, Hisui, Paldea) de Pokémon** — *31/12/2026*
- ✅ **Liste des méga-évolutions de Pokémon** — *31/12/2026*
- ✅ **Liste des formes gigamax de Pokémon** — *01/01/2027*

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

* **Manipulation de données** : `csv` (lecture/écriture de fichiers CSV), `re` (expressions régulières), `unquote` (décoder une URL).
* **Système et exécution** : `os`, `sys`, `time` (gestion des délais/pauses), `random` (génération aléatoire).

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

### Exemple de ligne du fichier CSV

```csv
25,Pikachu,Électrik,,1,6.0,0.4,Pokémon Souris,Statik,,Paratonnerre,,50.0,50.0,Jaune,35,55,40,50,50,90,"Pikachu (anglais : Pikachu ; japonais : ピカチュウ Pikachu) est un Pokémon Souris de type Électrik apparu dès la première génération. En tant que partenaire de Sacha, héros du dessin animé tiré du jeu, il est le plus célèbre des Pokémon et la mascotte officielle de la licence.",https://www.pokepedia.fr/images/thumb/e/e7/Pikachu-RFVF.png/250px-Pikachu-RFVF.png
```

---

## 🚀 Comment lancer le projet

### 1. Générer les fichiers CSV

Exécutez les scripts depuis la racine du projet avec l'option `-m` afin que Python résolve correctement les imports internes du package `src` :

```bash
python -m src.mains.main1                     # Génère les données de la 1G
python -m src.mains.main2                     # Génère les données de la 2G
python -m src.mains.main3                     # Génère les données de la 3G
python -m src.mains.main4                     # Génère les données de la 4G
python -m src.mains.main5                     # Génère les données de la 5G
python -m src.mains.main6                     # Génère les données de la 6G
python -m src.mains.main7                     # Génère les données de la 7G
python -m src.mains.main8                     # Génère les données de la 8G
python -m src.mains.main9                     # Génère les données de la 9G
python -m src.mains.main_alternative_forms    # Génère les données des formes alternatives de Pokémon
python -m src.mains.main_gigamax_forms        # Génère les données des formes gigamax de Pokémon
python -m src.mains.main_mega_evolutions      # Génère les données des méga-évolution de Pokémon
python -m src.mains.main_regional_forms       # Génère les données des formes régionales de Pokémon
```

### 2. Insérer les données dans PostgreSQL

Assurez-vous que les conteneurs Docker sont démarrés, puis lancez les scripts autonomes depuis la racine du projet (situés dans `db/`) :

```bash
python ./db/insert_pokemon1G.py data/pokedex1g.csv
python ./db/insert_pokemon2G.py data/pokedex2g.csv
python ./db/insert_pokemon3G.py data/pokedex3g.csv
python ./db/insert_pokemon4G.py data/pokedex4g.csv
python ./db/insert_pokemon5G.py data/pokedex5g.csv
python ./db/insert_pokemon1G.py data/pokedex6g.csv
python ./db/insert_pokemon2G.py data/pokedex7g.csv
python ./db/insert_pokemon3G.py data/pokedex8g.csv
python ./db/insert_pokemon4G.py data/pokedex9g.csv
python ./db/insert_pokemon_alternative_forms.py ./data/pokedex_alternative_forms.csv
python ./db/insert_pokemon_gigamax_forms.py ./data/pokedex_gigamax_forms.csv
python ./db/insert_pokemon_mega_evolutions.py ./data/pokedex_mega_evolutions.csv
python ./db/insert_pokemon_regional_forms.py ./data/pokedex_regional_forms.csv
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
Ce projet est uniquement éducatif et destiné à l'exploration de données ; il ne vise aucune exploitation commerciale.

---

## 📜 Licence

Ce projet est sous licence **MIT**. Voir le fichier `LICENSE` pour plus de détails.

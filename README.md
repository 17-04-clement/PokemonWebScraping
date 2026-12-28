![Python](https://img.shields.io/badge/Python-3.14-blue.svg)
![Scraping](https://img.shields.io/badge/Web%20Scraping-BeautifulSoup-success)
![Database](https://img.shields.io/badge/PostgreSQL-Docker-informational)
![Status](https://img.shields.io/badge/Progress-Gen%205%20on%20going-yellow)

# 🐾 Projet Pokédex – Pokémon (Utilisation du site Poképédia avec PostgreSQL)

Bienvenue dans mon projet personnel autour des Pokémon !  
Ici, pas de combat d'arène (quoique...), mais de la **donnée**, de la **base de données**, du **scraping**, et surtout… de la **passion**. 😎

---

## 📋 Prérequis

- **Python 3.14** ou supérieur
- **Docker Desktop**
- Un éditeur de code (VS Code recommandé)
- Une connexion internet stable (pour le scraping)

---

## 📁 Arborescence du projet

```text
📁 PokemonHTML
├── .venv/               # Environnement virtuel (ignoré par Git)
├── .vscode/             # Configuration éditeur (ignoré par Git)
│
├── data/                # Données extraites au format CSV
│   ├── pokedex1g.csv
│   ├── pokedex2g.csv
│   ├── pokedex3g.csv
│   └── pokedex4g.csv
│
├── db/                  # Scripts d'insertion en base de données
│   ├── insert_pokemon1G.py
│   ├── insert_pokemon2G.py
│   ├── insert_pokemon3G.py
│   └── insert_pokemon4G.py
│
├── src/                 # Code source du scraper
│   ├── mains/
│   │   ├── __init__.py
│   │   ├── main1.py
│   │   ├── main2.py
│   │   ├── main3.py
│   │   └── main4.py
│   ├── __init__.py
│   └── utils.py
│
├── .env                 # Variables d'environnement (ignoré par Git)
├── .env.example
├── .gitignore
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
- 🚧 **5ème Génération** — *En cours*

---

## 💾 Technologies et bibliothèques utilisées

### Langage & Infrastructure
* **Python 3.14** : Langage principal du projet.
* **Docker** : Conteneurisation de la base de données PostgreSQL en local.

### Bibliothèques externes
* **psycopg2** : Connexion et exécution de requêtes avec la base de données PostgreSQL.
* **requests** : Envoi de requêtes HTTP pour récupérer les pages web.
* **BeautifulSoup (`bs4`)** : Parsing HTML et extraction des données (web scraping).
* **python-dotenv** : Gestion des variables d'environnement via un fichier `.env`.

### Modules natifs (Bibliothèque standard)
* **Manipulation de données** : `csv` (lecture/écriture de fichiers CSV), `re` (expressions régulières).
* **Système et exécution** : `os`, `sys`, `time` (gestion des délais/pauses), `random` (génération aléatoire).

---

## 🐍 Installation des dépendances

Dans votre environnement virtuel (`.venv`) ou global :

```bash
pip install -r requirements.txt
```

---

## 🐋 Configuration Docker & Environnement

1. Dupliquez le fichier `.env.example` en `.env` à la racine du projet et renseignez vos propres identifiants :

```bash
cp .env.example .env
```

2. Lancez le conteneur PostgreSQL :

```bash
docker run --name pokemon-db \
    -e POSTGRES_USER=votre_user \
    -e POSTGRES_PASSWORD=votre_password \
    -e POSTGRES_DB=pokemon \
    -p 5432:5432 \
    -d postgres:latest
```

3. Vérifiez que le conteneur est bien lancé :

```bash
docker ps
```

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
python -m src.mains.main1    # Génère les données de la 1G
python -m src.mains.main2    # Génère les données de la 2G
python -m src.mains.main3    # Génère les données de la 3G
python -m src.mains.main4    # Génère les données de la 4G
```

### 2. Insérer les données dans PostgreSQL
Assurez-vous que le conteneur Docker est démarré, puis lancez les scripts autonomes situés dans `db/` :

```bash
python db/insert_pokemon1G.py data/pokedex1g.csv
python db/insert_pokemon2G.py data/pokedex2g.csv
python db/insert_pokemon3G.py data/pokedex3g.csv
python db/insert_pokemon4G.py data/pokedex4g.csv
```

> ⚠️ **Important** :
> - Vérifiez que la base PostgreSQL est accessible sur `localhost:5432`.
> - Respectez les temps d'attente intégrés entre les requêtes de scraping pour ne pas surcharger les serveurs de Poképédia.

---

## 👥 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
1. **Fork** le projet
2. Créer une branche pour votre fonctionnalité (`git checkout -b feature/ma-fonctionnalite`)
3. **Commit** vos changements (`git commit -m 'Ajout de la 5G'`)
4. **Push** sur votre branche (`git push origin feature/ma-fonctionnalite`)
5. Ouvrir une **Pull Request**

---

## 💼 Notes

Les données collectées proviennent de [Poképédia](https://www.pokepedia.fr/).  
Ce projet est uniquement éducatif et destiné à l'exploration de données ; il ne vise aucune exploitation commerciale.

---

## 📜 Licence

Ce projet est sous licence **MIT**. Voir le fichier `LICENSE` pour plus de détails.

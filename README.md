# 🐾 Projet Pokédex – Pokémon (Utilisation du site Poképédia avec PostgreSQL)

Bienvenue dans mon projet personnel autour des Pokémon !  
Ici, pas de combat d'arène (quoique...), mais de la **donnée**, de la **base de données**, du **scraping**, et surtout… de la **passion**. 😎

## 📋 Prérequis

- Python 3.12 ou supérieur
- Docker Desktop
- Un éditeur de code (VS Code recommandé)
- Une connexion internet stable (pour le scraping)

## 📁 Arborescence du projet

```
. PokemonHTML
|       +-- data
|           +-- pokedex1g.csv               # Fichier CSV contenant les données des 151 Pokémon de la 1G
            +-- pokedex2g.csv               # Fichier CSV contenant les données des 100 Pokémon de la 2G
            +-- pokedex3g.csv               # Fichier CSV contenant les données des 135 Pokémon de la 3G
|       +-- .gitignore
|       +-- connectDBAndInsertPokemon1G     # Script de connexion à PostgreSQL + insertion des données de la 1G
|       +-- connectDBAndInsertPokemon2G     # Script de connexion à PostgreSQL + insertion des données de la 2G
|       +-- connectDBAndInsertPokemon3G     # Script de connexion à PostgreSQL + insertion des données de la 3G
|       +-- LICENSE
|       +-- main1.py                        # Script Scraping principal pour la 1G
|       +-- main2.py                        # Script Scraping principal pour la 2G
|       +-- main3.py                        # Script Scraping principal pour la 3G
|       +-- README.md                       # Ce joli fichier
|       +-- requierement.txt                # Modules nécessaires pour exécuter le projet
|       +-- utils.py                        # Fonctions utilitaires (ex: nettoyage, formattage, fonctions de scraping, etc...)
```

---

## 🧪 Objectifs du projet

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

Exemple de ligne CSV sur PostgreSQL :
```csv
1,Bulbizarre,Plante;Poison,45,49,49,65,65,45,Engrais,Chlorophylle
```

---

## 🚀 Comment lancer le projet

1. Générer les fichiers CSV (dans l'ordre recommandé) :

```bash
python main1.py    # Génère les données de la 1G
python main2.py    # Génère les données de la 2G
python main3.py    # Génère les données de la 3G
```

2. Vérifier que la base PostgreSQL est lancée (voir section Docker)

3. Insérer les données dans PostgreSQL :

```bash
python .\connectDBAndInsertPokemon1G.py data/pokedex1g.csv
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

## 📜 License

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

---
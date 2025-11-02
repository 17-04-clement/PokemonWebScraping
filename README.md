# 🐾 Projet Pokédex – Pokémon (Utilisation du site Poképédia avec PostgreSQL)

Bienvenue dans mon projet personnel autour des Pokémon !  
Ici, pas de combat d’arène (quoique...), mais de la **donnée**, de la **base de données**, du **scraping**, et surtout… de la **passion**. 😎

## 📁 Arborescence du projet

```
. PokemonHTML
|       +-- data
|           +-- pokedex1g.csv               # Fichier CSV contenant les données des 151 Pokémon de la 1G
            +-- pokedex2g.csv               # Fichier CSV contenant les données des 100 Pokémon de la 2G
            +-- pokedex3g.csv               # Fichier CSV contenant les données des 135 Pokémon de la 3G
|       +-- main1.py                        # Script Scraping principal pour la 1G
        +-- main2.py                        # Script Scraping principal pour la 2G
        +-- main3.py                        # Script Scraping principal pour la 3G
|       +-- utils.py                        # Fonctions utilitaires (ex: nettoyage, formattage, fonctions de scraping, etc...)
|       +-- connectionDB&InsertPokemon.py   # Script de connexion à PostgreSQL + insertion des données
|       +-- requierement.txt                # Modules nécessaires pour exécuter le projet
|       +-- README.md                       # Ce joli fichier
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

## 💾 Technologies utilisées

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

## 🚀 Comment lancer le projet
Remplir le CSV :
Le fichier main1.py génère les données des Pokémon de la 1G et les place dans data/pokedex1g.csv
Le fichier main2.py génère les données des Pokémon de la 2G et les place dans data/pokedex2g.csv
Le fichier main3.py génère les données des Pokémon de la 3G et les place dans data/pokedex3g.csv

Insérer dans la base PostgreSQL :
Le fichier connectionDB&InsertPokemon.py lit le CSV et insère les données du fichier csv choisi dans la base de donnée :

```bash
python connectionDB&InsertPokemon.py
```
- ⚠️ Il faut s'assuré que la base PostgreSQL Docker est bien lancée et accessible au localhost:5432 (ou autre port)
# 🐾 Projet Pokédex Kanto – 151 Pokémon (Utilisation du site Poképédia avec PostgreSQL)

Bienvenue dans mon projet personnel autour des 151 premiers Pokémon de Kanto !  
Ici, pas de combat d’arène (quoique...), mais de la **donnée**, de la **base de données**, du **scraping**, et surtout… de la **passion**. 😎

## 📁 Arborescence du projet

```
. PokemonHTML
|       +-- data
|           +-- pokedex.csv                 # Fichier CSV contenant les données des 151 Pokémon
|       +-- main.py                         # Script principal (ex. scraping, traitement)
|       +-- utils.py                        # Fonctions utilitaires (ex: nettoyage, formattage)
|       +-- connectionDB&InsertPokemon.py   # Script de connexion à PostgreSQL + insertion des données
|       +-- requierement.txt                # Modules nécessaires pour exécuter le projet
|       +-- README.md                       # Ce joli fichier
```

---

## 🧪 Objectifs du projet

- Récupérer des informations des 151 Pokémon via **web scraping** (depuis Poképédia).
- Structurer les données sous forme de fichier CSV.
- Insérer ces données dans une **base PostgreSQL** (via Docker).
- Créer un socle de données exploitable pour des projets futurs 🔥

---

## 💾 Technologies utilisées

- **Python 3.11**
- **psycopg2** (pour la connexion à PostgreSQL)
- **csv**, **requests**, **BeautifulSoup** (pour le scraping et le traitement de données)
- **Docker** (pour la base PostgreSQL en local)

---

## 🐍 Installation des dépendances

Dans ton environnement virtuel ou global :

```bash
pip install -r requierement.txt
```

## 🚀 Comment lancer le projet
Remplir le CSV :
Le fichier main.py génère les données des Pokémon et les place dans data/pokedex.csv.

Insérer dans la base PostgreSQL :
Le fichier connectionDB&InsertPokemon.py lit le CSV et insère les données dans la base :

```bash
python connectionDB&InsertPokemon.py
```
- ⚠️ S'assuré que ta base PostgreSQL Docker est bien lancée et accessible à localhost:5432
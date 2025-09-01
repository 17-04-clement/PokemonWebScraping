import requests
from bs4 import BeautifulSoup
import time
import random

HEADERS = {
    "User-Agent": "Clément/1.0 (Projet perso, étudiant, pas méchant, juste pour le fun !)",
}

TYPES_POKEMON = [
    "Acier", "Combat", "Dragon", "Eau", "Électrik", "Feu", "Fée", "Glace",
    "Insecte", "Normal", "Plante", "Poison", "Psy", "Roche", "Sol",
    "Spectre", "Ténèbres", "Vol"
]

import re

def clean_text(text):
    # Remplace les espaces insécables et autres caractères chelous
    text = text.replace("\u202f", " ").replace("\xa0", " ")
    # Supprime les espaces multiples
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def get_page_soup(nom_pokemon):
    url = f"https://www.pokepedia.fr/{nom_pokemon}"
    response = requests.get(url, headers=HEADERS)

    if response.status_code != 200:
        print(f"❌ Erreur {response.status_code} pour {nom_pokemon}")
        return None

    soup = BeautifulSoup(response.text, 'html.parser')
    time.sleep(random.uniform(1, 3))  # Pause random entre les requêtes
    return soup


def extract_description(soup):
    if not soup:
        return "Intro non trouvée"

    content_div = soup.find("div", class_="mw-parser-output")
    if content_div:
        for p in content_div.find_all("p", recursive=False):
            if p.text.strip():
                return clean_text(p.text)
    return "Intro non trouvée"


def extract_generation(soup):
    generations = {
        "première": 1,
        "deuxième": 2,
        "troisième": 3,
        "quatrième": 4,
        "cinquième": 5,
        "sixième": 6,
        "septième": 7,
        "huitième": 8,
        "neuvième": 9,
    }

    catlinks = soup.find("div", id="mw-normal-catlinks")
    if catlinks:
        for a in catlinks.find_all("a", title=True):
            if "génération" in a["title"].lower():
                text = a.get_text(strip=True).lower()
                for mot, num in generations.items():
                    if mot in text:
                        return f"Génération {num}"
    return "Génération inconnue"


def extract_weight(soup):
    # Chercher toutes les lignes du tableau (tr)
    lignes = soup.find_all('tr')
    for ligne in lignes:
        header = ligne.find('th')
        if header and 'Poids' in header.text:
            poids_td = ligne.find('td')
            if poids_td:
                return poids_td.text.strip()
    return "Poids non trouvé"


def extract_height(soup):
    # Chercher toutes les lignes du tableau (tr)
    lignes = soup.find_all('tr')
    for ligne in lignes:
        header = ligne.find('th')
        if header and 'Taille' in header.text:
            taille_td = ligne.find('td')
            if taille_td:
                return taille_td.text.strip()
    return "Taille non trouvée"


def extract_category(soup):
    # Chercher la catégorie du Pokémon
    categorie = soup.find('th', text='Catégorie')
    if categorie:
        categorie_td = categorie.find_next_sibling('td')
        if categorie_td:
            return categorie_td.text.strip()
    return "Catégorie non trouvée"


def extract_talents(soup):
    # Chercher les capacités du Pokémon
    if not soup:
        return []
    abilities = []
    abilities_section = soup.find('th', text='Talents') or soup.find('th', text='Talent')
    if abilities_section:
        abilities_td = abilities_section.find_next_sibling('td')
        if abilities_td:
            for ability in abilities_td.find_all('a'):
                if ability.text.strip() != "talent caché":
                    abilities.append(ability.text.strip())
    if len(abilities) >= 2:
        abilities[-1] = abilities[-1] + " (talent caché)"
    return abilities if abilities else ["Aucune capacité trouvée"]


def extract_types(soup):
    # Chercher les types du Pokémon
    if not soup:
        return []
    
    types = []
    types_section = soup.find('th', text='Types') or soup.find('th', text='Type')
    if types_section:
        types_td = types_section.find_next_sibling('td')
        if types_td:
            for type_tag in types_td.find_all('a'):
                for pokemon_type in TYPES_POKEMON:
                    if pokemon_type.lower() in type_tag.get("title", "").lower():
                        types.append(pokemon_type)
    return types


def extract_gender(soup):
    # Chercher le genre du Pokémon
    if not soup:
        return "Sexe non trouvé"
    
    sexe_section = soup.find('th', text='Sexe')
    if sexe_section:
        sexe_td = sexe_section.find_next_sibling('td')
        if sexe_td:
            return clean_text(sexe_td.text)
    return "Sexe non trouvé"

def extract_color(soup):
    # Chercher la couleur du Pokémon
    if not soup:
        return "Couleur non trouvée"

    lignes = soup.find_all('tr')
    for ligne in lignes:
        header = ligne.find('th')
        if header and 'Couleur' in header.text:
            td = ligne.find('td')
            if td:
                return clean_text(td.text)
    return "Couleur non trouvée"



def extract_base_stats(soup):
    # Chercher les statistiques de base du Pokémon

    stat_aliases = {
        "PV": ["PV", "Points de vie", "P V"],
        "Attaque": ["Attaque"],
        "Défense": ["Défense"],
        "Attaque Spéciale": ["Attaque Spéciale"],
        "Défense Spéciale": ["Défense Spéciale"],
        "Vitesse": ["Vitesse"]
    }

    stats = {k: None for k in stat_aliases}

    if not soup:
        return stats

    tables = soup.find_all("table")

    for table in tables:
        if all(any(alias in table.text for alias in aliases) for aliases in stat_aliases.values()):
            rows = table.find_all("tr")
            for row in rows:
                cells = row.find_all(["th", "td"])
                if len(cells) >= 2:
                    nom_stat = cells[0].text.strip()
                    valeur_stat = cells[1].text.strip()
            
                    for stat_name, aliases in stat_aliases.items():
                        if any(alias in nom_stat for alias in aliases):
                            stats[stat_name] = valeur_stat
            break

    return stats


def extract_image_url(soup):
    if not soup:
        return None
    # Cherche le span avec la classe "pageimage"
    pageimage_span = soup.find('span', class_='pageimage')
    if pageimage_span:
        img = pageimage_span.find('img')
        if img and img.has_attr('src'):
            url = img['src']
            # Si l'url est relative (commence pas par http), ajoute le préfixe
            if url.startswith('//'):
                url = 'https:' + url
            elif url.startswith('/'):
                url = 'https://www.pokepedia.fr' + url
            return url
    return None


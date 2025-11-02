import requests
from bs4 import BeautifulSoup
import time
import random
import re

HEADERS = {
    "User-Agent": "Clément/1.0 (Projet perso, étudiant, pas méchant, juste pour le fun !)",
}

TYPES_POKEMON = [
    "Acier", "Combat", "Dragon", "Eau", "Électrik", "Feu", "Fée", "Glace",
    "Insecte", "Normal", "Plante", "Poison", "Psy", "Roche", "Sol",
    "Spectre", "Ténèbres", "Vol"
]

def clean_text(text):
    # Remplace les espaces insécables et autres caractères chelous
    text = text.replace("\u202f", " ").replace("\xa0", " ")
    text = text.replace("²", " ")  # Supprimer les caractères superflus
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
                poids_td_kg = poids_td.text.split('kg')[0].strip().replace(',', '.')
                return poids_td_kg + ' kg'
    return "Poids non trouvé"


def extract_height(soup):
    # Chercher toutes les lignes du tableau (tr)
    lignes = soup.find_all('tr')
    for ligne in lignes:
        header = ligne.find('th')
        if header and 'Taille' in header.text:
            taille_td = ligne.find('td')
            if taille_td:
                taille_td_m = taille_td.text.split('m')[0].strip().replace(',', '.')
                return taille_td_m + ' m'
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
    if not soup:
        return []

    abilities = []
    has_hidden = False

    abilities_section = soup.find('th', string=lambda t: t and 'Talent' in t)

    def is_valid_ability(text: str) -> bool:
        txt = text.lower()
        if "génération" in txt:
            return False
        if "talent cach" in txt:
            return False
        return True

    if abilities_section:
        abilities_td = abilities_section.find_next_sibling('td')

        if not abilities_td:
            tr_parent = abilities_section.find_parent('tr')
            if tr_parent:
                next_tr = tr_parent.find_next_sibling('tr')
                if next_tr:
                    for td in next_tr.find_all('td'):
                        if "talent cach" in td.get_text(strip=True).lower():
                            has_hidden = True
                        for ability in td.find_all('a'):
                            text = ability.text.strip()
                            if is_valid_ability(text):
                                abilities.append(text)
        else:
            if "talent cach" in abilities_td.get_text(strip=True).lower():
                has_hidden = True
            for ability in abilities_td.find_all('a'):
                text = ability.text.strip()
                if is_valid_ability(text):
                    abilities.append(text)

    if has_hidden and abilities:
        abilities[-1] += " (talent caché)"

    return abilities if abilities else ["Aucune capacité trouvée"]



# def extract_types(soup):
#     # Chercher les types du Pokémon
#     if not soup:
#         return []
    
#     types = []
#     types_section = soup.find('th', text='Types') or soup.find('th', text='Type')
#     if types_section:
#         types_td = types_section.find_next_sibling('td')
#         if types_td:
#             for type_tag in types_td.find_all('a'):
#                 for pokemon_type in TYPES_POKEMON:
#                     if pokemon_type.lower() in type_tag.get("title", "").lower():
#                         types.append(pokemon_type)
#     return types


def extract_types(soup):
    if not soup:
        return []

    types = []

    # 1 Types simples
    types_section = soup.find('th', text='Types') or soup.find('th', text='Type')
    if types_section:
        types_td = types_section.find_next_sibling('td')
        if types_td:
            for type_tag in types_td.find_all('a'):
                title = type_tag.get("title", "")
                for t in TYPES_POKEMON:
                    if t.lower() in title.lower():
                        types.append(t)

    # 2 Types des formes multiples
    tds = soup.find_all("td", style=lambda s: s and "text-align:center" in s)
    for td in tds:
        form_tag = td.find("small")
        forme = form_tag.get_text(strip=True) if form_tag else None

        # Ignorer Méga et autres anomalies
        if forme and ("Méga-Évolution" in forme or "EB" in forme or "▼" in forme):
            continue

        # Nettoyer le nom de la forme
        if forme:
            # Extraire ce qui est entre parenthèses si possible
            match = re.search(r"\((.*?)\)", forme)
            forme_clean = match.group(1).strip() if match else forme
        else:
            forme_clean = None

        # Types valides
        form_types = []
        for type_tag in td.find_all("a"):
            title = type_tag.get("title", "")
            for t in TYPES_POKEMON:
                if t.lower() in title.lower():
                    form_types.append(t)
                    break

        if form_types:
            if forme_clean:
                types.append(f"{', '.join(form_types)} ({forme_clean})")
            else:
                types.append(", ".join(form_types))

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

    # Trouver les tableaux de stats
    tables = soup.find_all("table", class_=lambda c: c and c.startswith("tableaustandard"))
    tables_tab_stats = []

    for table in tables:
        ths = table.find_all("th")
        for th in ths:
            if "statistiques indicatives" in th.get_text(strip=True).lower():
                tables_tab_stats.append(table)
                break  # pas besoin de continuer à inspecter ce tableau

    formes_stats = []
    for table in tables_tab_stats:
        # --- Extraire les lignes de stats ---
        stats = {}
        rows = table.find_all("tr")

        for row in rows:
            cols = row.find_all("td")
            if len(cols) >= 2:
                stat_name = cols[0].get_text(strip=True)
                stat_name = stat_name.replace("²", "")
                stat_value = cols[1].get_text(strip=True)

                # Filtrer les vraies stats de base
                if stat_name.lower() in ["pv", "attaque", "défense", "attaque spéciale", "défense spéciale", "vitesse"]:
                    stats[stat_name] = int(stat_value)

        formes_stats.append(stats)

    return len(formes_stats), formes_stats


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


def clean_forme_name(raw_title):
    # Nettoyage du titre : enlever [modifier], garder avant parenthèse, trim espaces
    title = re.sub(r'\[modifier\]', '', raw_title)
    title = re.split(r'\(', title)[0]
    title = title.strip()
    return title
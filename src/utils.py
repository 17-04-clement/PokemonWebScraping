import requests
from bs4 import BeautifulSoup
import time
import random
import re
from urllib.parse import unquote

HEADERS = {
    "User-Agent": (
        "ClementPokeScraper/1.0"
        "(https://github.com/17-04-clement/PokemonWebScraping; projet etudiant educatif)"
    )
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
    text = re.sub(r'\[\d+\]', '', text)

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

def extract_pokedex_number(soup):

    if not soup:
        return None

    span = soup.find('span', class_='explain', title='Numérotation nationale')

    if span:

        match = re.search(r'\d+', span.get_text())

        if match:
            return int(match.group())

    return None

def extract_description(soup):

    if not soup:
        return None

    content_div = soup.find("div", class_="mw-parser-output")

    if content_div:

        for p in content_div.find_all("p"):

            if p.find_parent("table"):
                continue

            text = clean_text(p.text)

            # Ignore les bandeaux d'homonymie ("Attention : cet article traite...")
            if text.lower().startswith(("attention :", "cet article concerne")):
                continue

            if len(text) > 30:
                return text

    return None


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

    if not soup:
        return None

    for ligne in soup.find_all('tr'):

        header = ligne.find('th')

        if header and 'Poids' in header.text:

            # 1. Cas classique : <td> juste à côté du <th>
            poids_td = ligne.find('td')

            # 2. Cas des formes multiples : la valeur est sur la ligne <tr> suivante
            if not poids_td and ligne.find_next_sibling('tr'):
                poids_td = ligne.find_next_sibling('tr').find('td')

            if poids_td:

                match = re.search(r'[\d.,]+', poids_td.text)

                if match:
                    return match.group().replace(',', '.') + ' kg'

    return None


def extract_height(soup):

    if not soup:
        return None

    for ligne in soup.find_all('tr'):

        header = ligne.find('th')

        if header and 'Taille' in header.text:

            # 1. Cas classique : <td> juste à côté du <th>
            taille_td = ligne.find('td')

            # 2. Cas des formes multiples : la valeur est sur la ligne <tr> suivante
            if not taille_td and ligne.find_next_sibling('tr'):
                taille_td = ligne.find_next_sibling('tr').find('td')

            if taille_td:
                match = re.search(r'[\d.,]+', taille_td.text)

                if match:
                    return match.group().replace(',', '.') + ' m'

    return None


def extract_category(soup):

    if not soup:
        return None

    for ligne in soup.find_all('tr'):

        header = ligne.find('th')

        if header and 'Catégorie' in header.text:

            # 1. Cas classique : <td> juste à côté du <th>
            cat_td = ligne.find('td')

            # 2. Cas des formes multiples (ex: Bargantua) : la valeur est sur la ligne <tr> suivante
            if not cat_td and ligne.find_next_sibling('tr'):
                cat_td = ligne.find_next_sibling('tr').find('td')

            if cat_td:
                return clean_text(cat_td.text).split("(")[0].strip()

    return None


def extract_talents(soup):

    if not soup:
        return []

    abilities = []
    abilities_section = soup.find('th', string=lambda t: t and 'Talent' in t)

    def is_valid_ability(text: str) -> bool:
        txt = text.lower()
        return "génération" not in txt and "talent cach" not in txt

    if abilities_section:

        target_elements = []
        abilities_td = abilities_section.find_next_sibling('td')

        if abilities_td:
            target_elements.append(abilities_td)
        else:

            tr_parent = abilities_section.find_parent('tr')

            if tr_parent and tr_parent.find_next_sibling('tr'):

                tds = tr_parent.find_next_sibling('tr').find_all('td')

                if tds:

                    # Prend uniquement le 1er <td> (la forme de base : Alternative / Terrestre)
                    target_elements.append(tds[0])

                    if len(tds) > 1 and "spécial" in tds[0].get_text().lower():
                        target_elements.append(tds[1])

        for td in target_elements:

            for ability in td.find_all('a'):

                if ability.find_parent(['small', 'sup']):
                    continue

                text = ability.text.strip()

                if not is_valid_ability(text):
                    continue

                sib = ability.next_sibling
                small_text = ""

                while sib and getattr(sib, 'name', None) not in ['br', 'a']:

                    if getattr(sib, 'name', None) == 'small':
                        small_text += " " + sib.get_text(" ", strip=True).lower()

                    elif isinstance(sib, str):
                        small_text += " " + sib.strip().lower()

                    sib = sib.next_sibling

                # Ignore les talents réservés à une forme alternative (ex: "(Forme Originelle)", "(Forme Céleste)")
                if "forme " in small_text and "forme coffre" not in small_text:
                    continue

                # 1. Vrai ancien talent (contient "jusqu'à", "avant", "générations" au pluriel, ou un tiret "3G-6G")
                is_past = any(mot in small_text for mot in ["jusqu'à", "avant", "générations"]) or bool(re.search(r'\d+g\s*[-–]\s*\d+g', small_text))

                if is_past:
                    abilities.append(f"{text} (ancien talent)")

                # 2. Sinon, si ce talent précis est suivi de "(talent caché)"
                elif "talent cach" in small_text:
                    abilities.append(f"{text} (talent caché)")

                # 3. Sinon, talent normal actuel
                else:
                    abilities.append(text)

    return abilities


def extract_types(soup):

    if not soup:
        return []

    types = []

    # 1. Cas classique : 1 seule forme (th = 'Type' ou 'Types')
    types_section = soup.find('th', string=lambda t: t and t.strip() in ['Type', 'Types'])

    if types_section:

        types_td = types_section.find_next_sibling('td')

        if types_td:

            for type_tag in types_td.find_all('a'):

                title = type_tag.get("title", "")

                for t in TYPES_POKEMON:

                    if t.lower() in title.lower() and t not in types:
                        types.append(t)

            if types:
                return types

    # 2. Cas des Pokémon à formes multiples (ex: Rattata) : on prend UNIQUEMENT la 1ère cellule (forme de base)
    first_td = soup.find("td", style=lambda s: s and "text-align:center" in s)

    if first_td:

        for type_tag in first_td.find_all("a"):

            title = type_tag.get("title", "")

            for t in TYPES_POKEMON:

                if t.lower() in title.lower() and t not in types:
                    types.append(t)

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
                return clean_text(td.text).split("(")[0].strip()

    return "Couleur non trouvée"


def extract_base_stats(soup):

    # 1. Lit la forme directement depuis l'image retenue par extract_image_url
    forme_principale = ""
    img_url = extract_image_url(soup)

    if img_url:

        decoded_url = unquote(img_url).replace("_", " ")
        match = re.search(r'\(([^)]+)\)', decoded_url)

        if match:
            forme_principale = match.group(1).strip().lower().replace(" ", "")

    # 2. Récupère tous les tableaux de stats
    tables = soup.find_all("table", class_=lambda c: c and c.startswith("tableaustandard"))
    tables_tab_stats = []

    for table in tables:

        for th in table.find_all("th"):

            if "statistiques indicatives" in th.get_text(strip=True).lower():
                tables_tab_stats.append(table)
                break

    formes_stats = []

    for table in tables_tab_stats:

        caption = table.find("caption")

        if caption:
            nom_forme = clean_forme_name(caption.get_text(strip=True))
        else:
            prev_title = table.find_previous(["h3", "h4", "h5", "p"])
            nom_forme = clean_forme_name(prev_title.get_text(strip=True)) if prev_title else ""

        stats = {}

        for row in table.find_all("tr"):

            cols = row.find_all("td")

            if len(cols) >= 2:
                stat_name = cols[0].get_text(strip=True).replace("²", "")
                stat_value = cols[1].get_text(strip=True)

                if stat_name.lower() in ["pv", "attaque", "défense", "attaque spéciale", "défense spéciale", "vitesse"]:
                    stats[stat_name] = int(stat_value)

        formes_stats.append({"forme": nom_forme, "stats": stats})

    # 3. Place en position 0 le tableau qui correspond à l'image retenue
    if forme_principale and len(formes_stats) > 1:

        for i in reversed(range(len(formes_stats))):

            if forme_principale in formes_stats[i]["forme"].lower().replace(" ", ""):

                formes_stats.insert(0, formes_stats.pop(i))

                break

    return len(formes_stats), formes_stats

def extract_image_url(soup):

    if not soup:
        return None

    def format_url(url):
        if url.startswith('//'):
            return 'https:' + url
        elif url.startswith('/'):
            return 'https://pokepedia.fr' + url
        return url

    # 1. Image principale par défaut (pageimage)
    pageimage_span = soup.find('span', class_='pageimage')
    default_url = None

    if pageimage_span:

        img = pageimage_span.find('img')

        if img and img.has_attr('src'):
            default_url = format_url(img['src'])

    # 2. Si l'image par défaut contient une forme entre parenthèses, vérifie s'il existe une forme de base ("diurne", "50_%") dans les miniatures
    if default_url and "(" in unquote(default_url):

        for img in soup.find_all('img', src=True):

            src = img['src']

            if "/images/thumb/" in src:

                decoded_src = unquote(src).lower().replace("_", " ")

                if any(mot in decoded_src for mot in ["forme diurne", "forme 50 %", "héros aguerri", "style poing final", "mâle", "cape plante"]):
                    return re.sub(r'/\d+px-', '/250px-', format_url(src))

    return default_url


def clean_forme_name(raw_title):

    # Nettoyage du titre : enlever [modifier], garder avant parenthèse, trim espaces
    title = re.sub(r'\[modifier\]', '', raw_title)
    title = re.split(r'\(', title)[0]
    title = title.strip()

    return title

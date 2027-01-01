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

    if not soup:
        return "Couleur non trouvée"

    COULEURS_VALIDES = ["Blanc", "Bleu", "Brun", "Gris", "Jaune", "Noir", "Rose", "Rouge", "Vert", "Violet"]
    FORMES_BASE_COULEUR = ["cape plante", "forme normale", "style flamenco", "masque turquoise", "mâle", "forme diurne", "forme 50 %", "forme parade"]

    for ligne in soup.find_all('tr'):

        header = ligne.find('th')

        if header and 'Couleur' in header.text:

            td = ligne.find('td')

            if td:

                txt = clean_text(td.get_text(" "))
                # Cherche si une mention spécifique à la forme de base existe (ex: "Vert (Cape Plante, depuis la 7G)")
                trouvee = ""
                for m in re.finditer(r'(' + '|'.join(COULEURS_VALIDES) + r')\s*\(([^)]+)\)', txt, flags=re.IGNORECASE):

                    if any(fb in m.group(2).lower() for fb in FORMES_BASE_COULEUR):
                        trouvee = m.group(1).capitalize()

                return trouvee if trouvee else txt.split("(")[0].strip()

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


def extract_alternative_forms(soup, page_name):

    if not soup:
        return []

    PAGES_DEDIEES = {
        "Kyurem_Blanc", "Kyurem_Noir",
        "Necrozma_Crinière_du_Couchant", "Necrozma_Ailes_de_l'Aurore",
        "Sylveroy,_le_Cavalier_du_Froid", "Sylveroy,_le_Cavalier_d'Effroi"
    }

    # 1. Réutilisation directe de vos fonctions existantes pour les infos communes
    num_pokedex = extract_pokedex_number(soup)
    nom_base = page_name.split("_")[0].replace(",", "")
    gen_raw = extract_generation(soup)
    gen_num = re.search(r'\d+', str(gen_raw))
    generation = int(gen_num.group()) if gen_num else ""
    categorie = extract_category(soup) or ""
    description = extract_description(soup) or ""
    couleur_defaut = extract_color(soup)
    genre = extract_gender(soup)
    pct_f, pct_m = "", ""
    if couleur_defaut == "Couleur non trouvée":
        couleur_defaut = ""

    if genre and "asexué" not in genre.lower() and "non trouvé" not in genre.lower():

        mf = re.search(r'([\d.,]+)\s*%\s*femelle', genre.lower())
        mm = re.search(r'([\d.,]+)\s*%\s*m[âa]le', genre.lower())

        if mf or mm:
            pct_f = float(mf.group(1).replace(",", ".")) if mf else 0.0
            pct_m = float(mm.group(1).replace(",", ".")) if mm else 0.0

    # 2. Extraction dynamique des tableaux de stats via votre fonction existante
    _, formes_stats = extract_base_stats(soup)
    infobox = soup.find("table", class_=lambda c: c and "ficheinfo" in c)

    def get_cells(label):

        if not infobox:
            return []

        for tr in infobox.find_all("tr"):

            th = tr.find("th", recursive=False)

            if th and label.lower() in th.get_text().lower():

                cells = tr.find_all("td", recursive=False)
                curr = tr.find_next_sibling("tr")

                while curr and not curr.find("th", recursive=False):
                    cells.extend(curr.find_all("td", recursive=False))
                    curr = curr.find_next_sibling("tr")

                return cells

        return []

    types_cells = get_cells("Type")
    talents_cells = get_cells("Talent")
    poids_cells = get_cells("Poids")
    taille_cells = get_cells("Taille")
    couleur_cells = get_cells("Couleur")

    # 3. Découverte dynamique des formes : priorité aux <ul class="gallery">, puis repli sur les images Nom_(Forme)
    img_base_url = extract_image_url(soup) or ""
    forme_base_cle = ""
    match_base = re.search(r'\(([^)]+)\)', unquote(img_base_url))
    if match_base:
        forme_base_cle = match_base.group(1).replace("_", " ").strip().lower().replace(" ", "")

    FORMES_DEJA_EN_BASE = {
        "formenormale", "formeterrestre", "styleflamenco", "masqueturquoise",
        "formecoffre", "formeordinaire", "têtedegel", "formetêtedegel",
        "moderassasié", "capeplante", "aspectnormal", "formechant",
        "formesauvage", "hérosaguerri", "formehérosaguerri", "stylepoingfinal",
        "formediurne", "forme50%", "formeparade", "formemétéore",
        "formesolitaire", "mâle", "modenormal", "hoopaenchaîné",
        "formaigüe", "formegrave" if page_name != "Salarsen" else "",
        "taillenormale", "variéténormale", "variétépetite", "noyaurouge",
        "racecombative", "depaldea"
    }

    formes_decouvertes = []
    vues = set(FORMES_DEJA_EN_BASE)

    if forme_base_cle:
        vues.add(forme_base_cle)

    def format_thumb_url(src):
        return ("https:" + src) if src.startswith("//") else ("https://pokepedia.fr" + src if src.startswith("/") else src)

    # A. Parcourt d'abord les galeries officielles (<ul class="gallery">) avant les sections secondaires
    content = soup.find("div", class_="mw-parser-output") or soup

    for el in content.find_all(["h2", "ul"]):

        if el.name == "h2":

            titre_h2 = el.get_text().lower()

            if any(sec in titre_h2 for sec in ["imagerie", "apparition", "jeu de cartes", "localisation", "capacité"]):
                break

        if el.name == "ul" and "gallery" in (el.get("class") or []):

            for li in el.find_all("li", class_="gallerybox"):

                gtext = li.find("div", class_="gallerytext")
                img = li.find("img", src=True)

                if gtext and img:

                    nom_forme_brut = clean_text(gtext.get_text())

                    if not nom_forme_brut or "." in nom_forme_brut or any(x in nom_forme_brut.lower() for x in [
                        "chromatique", "dos", "gigamax", "méga", "cellule", "cœur",
                        "crinière du couchant", "ailes de l'aurore", "artwork", "image",
                        "infotisma", "drone", "dj ", "moticyclette", "motisma-dex", "motismart",
                        "de galar", "forme de base"
                    ]):
                        continue

                    nom_forme_brut = re.sub(rf'^{re.escape(nom_base)}\s+(au\s+|à\s+la\s+|à\s+l\'\s*)?', '', nom_forme_brut, flags=re.IGNORECASE).strip()
                    nom_forme_brut = nom_forme_brut.split("/")[0].strip()

                    if not nom_forme_brut or nom_forme_brut.lower() == nom_base.lower():
                        continue

                    cle = re.sub(r'^forme', '', nom_forme_brut.lower().replace(" ", ""))

                    if cle in vues or f"forme{cle}" in vues:
                        continue

                    vues.add(cle)
                    formes_decouvertes.append((nom_forme_brut, format_thumb_url(img["src"])))

    # B. Complète avec les images "Nom_(Forme)" de l'infobox
    for img in soup.find_all("img", src=True):

        src = img["src"]

        if "/images/thumb/" in src:

            decoded = unquote(src)
            filename = re.sub(r'^\d+px-', '', decoded.split("/")[-1])
            match = re.match(rf'^{re.escape(nom_base)}[_\s]+\(([^)]+)\)', filename, re.IGNORECASE)

            if match:

                nom_forme_brut = match.group(1).replace("_", " ").strip()

                if any(x in nom_forme_brut.lower() for x in [
                    "chromatique", "dos", "home", "go", "masters", "unite", "pokéwood",
                    "gigamax", "méga", "official game art", "cellule", "cœur",
                    "crinière du couchant", "ailes de l'aurore"
                ]):
                    continue

                cle = re.sub(r'^forme', '', nom_forme_brut.lower().replace(" ", ""))

                if cle in vues or f"forme{cle}" in vues:
                    continue

                vues.add(cle)
                formes_decouvertes.append((nom_forme_brut, format_thumb_url(src)))

    if page_name in PAGES_DEDIEES:
        formes_decouvertes = [(page_name.replace("_", " "), img_base_url)]
    elif page_name == "Darumacho_de_Galar":
        formes_decouvertes = [(f, u) for f, u in formes_decouvertes if "transe" in f.lower()]
    elif page_name == "Tauros_de_Paldea":
        formes_decouvertes = [(f, u) for f, u in formes_decouvertes if any(r in f.lower() for r in ["flamboyante", "aquatique"])]
    elif not formes_decouvertes and len(formes_stats) > 1:

        for item in formes_stats:

            f_clean = item["forme"]
            cle = re.sub(r'^forme', '', f_clean.lower().replace(" ", ""))

            if not cle or cle in vues or f"forme{cle}" in vues or "transfert" in cle:
                continue

            vues.add(cle)
            formes_decouvertes.append((f_clean, ""))

    resultats = []
    STOP_WORDS = {
        "forme", "style", "masque", "motisma", "cape", "variété", "taille",
        "motif", "mode", "noyau", "de", "du", "la", "le", "cheniselle"
    }

    for idx_forme, (nom_forme, image_url) in enumerate(formes_decouvertes):

        cle_forme = nom_forme.lower().replace(" ", "")

        if page_name in PAGES_DEDIEES:
            nom_complet = nom_forme
        elif page_name == "Darumacho_de_Galar":
            nom_complet = f"Darumacho de Galar ({nom_forme})"
        elif page_name == "Tauros_de_Paldea":
            nom_complet = f"Tauros de Paldea ({nom_forme})"
        else:
            nom_complet = f"{nom_base} ({nom_forme})"

        mots_cles = [m.strip("()") for m in nom_forme.lower().split() if m.strip("()") not in STOP_WORDS]

        # A. Tableau de stats le plus récent correspondant à cette forme
        stats = formes_stats[0]["stats"] if formes_stats else {}
        for item in reversed(formes_stats):

            txt_stat = item["forme"].lower().replace(" ", "")

            if (cle_forme and cle_forme in txt_stat) or any(mc in item["forme"].lower() for mc in mots_cles):
                stats = item["stats"]
                break

        # B. Types dans les cellules récupérées de l'infobox
        types = []

        if page_name == "Tauros_de_Paldea":
            types = ["Combat", "Feu"] if "flamboyante" in nom_forme.lower() else ["Combat", "Eau"]

        elif nom_forme.lower().startswith("type "):

            t_candidat = nom_forme[5:].strip()

            for t in TYPES_POKEMON:

                if t.lower() == t_candidat.lower():
                    types = [t]
                    break

        if not types and types_cells:

            cible_cell = None

            for cell in types_cells:

                txt_c = cell.get_text(" ", strip=True).lower()

                if any(mc in txt_c for mc in mots_cles):
                    cible_cell = cell
                    break

            if not cible_cell:
                pos = idx_forme if page_name in PAGES_DEDIEES else idx_forme + 1
                cible_cell = types_cells[pos] if pos < len(types_cells) else types_cells[0]

            for a in cible_cell.find_all("a"):

                title = a.get("title", "")

                for t in TYPES_POKEMON:

                    if t.lower() in title.lower() and t not in types:
                        types.append(t)

        # C. Talents
        pos = idx_forme if page_name in PAGES_DEDIEES else idx_forme + 1
        tal_cell = None

        for cell in talents_cells:

            txt_c = cell.get_text(" ", strip=True).lower()

            if any(mc in txt_c for mc in mots_cles):
                tal_cell = cell
                break

        if not tal_cell and talents_cells:
            tal_cell = talents_cells[pos] if pos < len(talents_cells) else talents_cells[0]

        normaux, caches, anciens = [], [], []

        if tal_cell:

            for a in tal_cell.find_all("a"):

                if a.find_parent(["small", "sup"]):
                    continue

                txt = a.text.strip()

                if "génération" in txt.lower() or "talent cach" in txt.lower():
                    continue

                sib = a.next_sibling
                small_text = ""

                while sib and getattr(sib, 'name', None) not in ['br', 'a']:

                    if getattr(sib, 'name', None) == 'small':
                        small_text += " " + sib.get_text(" ", strip=True).lower()
                    elif isinstance(sib, str):
                        small_text += " " + sib.strip().lower()

                    sib = sib.next_sibling

                if any(mot in small_text for mot in ["jusqu'à", "avant", "générations"]) or bool(re.search(r'\d+g\s*[-–]\s*\d+g', small_text)):
                    anciens.append(txt)
                elif "talent cach" in small_text:
                    caches.append(txt)
                else:
                    normaux.append(txt)

        # D. Poids, Taille et Couleur
        p_cell = next((c for c in poids_cells if any(mc in c.get_text().lower() for mc in mots_cles)), None)

        if not p_cell and poids_cells:
            p_cell = poids_cells[pos] if pos < len(poids_cells) else poids_cells[0]

        t_size_cell = next((c for c in taille_cells if any(mc in c.get_text().lower() for mc in mots_cles)), None)

        if not t_size_cell and taille_cells:
            t_size_cell = taille_cells[pos] if pos < len(taille_cells) else taille_cells[0]

        c_cell = couleur_cells[pos] if pos < len(couleur_cells) else (couleur_cells[0] if couleur_cells else None)

        poids = re.search(r'[\d.,]+', p_cell.text).group().replace(',', '.') if p_cell and re.search(r'[\d.,]+', p_cell.text) else ""
        taille = re.search(r'[\d.,]+', t_size_cell.text).group().replace(',', '.') if t_size_cell and re.search(r'[\d.,]+', t_size_cell.text) else ""
        couleur = couleur_defaut
        if c_cell:
            COULEURS_VALIDES = ["Blanc", "Bleu", "Brun", "Gris", "Jaune", "Noir", "Rose", "Rouge", "Vert", "Violet"]
            txt_c = clean_text(c_cell.get_text(" "))
            trouvee = ""
            # Cherche "Couleur (Forme ...)" dans la cellule (en prenant la mention la plus récente)
            for m in re.finditer(r'(' + '|'.join(COULEURS_VALIDES) + r')\s*\(([^)]+)\)', txt_c, flags=re.IGNORECASE):
                if any(mc in m.group(2).lower() for mc in mots_cles):
                    trouvee = m.group(1).capitalize()
            couleur = trouvee if trouvee else txt_c.split("(")[0].strip()
        if couleur == "Couleur non trouvée" or "(" in couleur or ")" in couleur:
            couleur = couleur_defaut

        resultats.append({
            "numero_pokedex": num_pokedex or "",
            "nom": nom_complet,
            "type1": types[0] if len(types) > 0 else "",
            "type2": types[1] if len(types) > 1 else "",
            "generation": generation,
            "poids_kg": poids,
            "taille_m": taille,
            "categorie": categorie,
            "talent1": normaux[0] if len(normaux) > 0 else "",
            "talent2": normaux[1] if len(normaux) > 1 else "",
            "talent_cache": caches[0] if caches else "",
            "ancien_talent": anciens[0] if anciens else "",
            "pct_femelle": pct_f,
            "pct_male": pct_m,
            "couleur": couleur,
            "pv": stats.get("PV", ""),
            "attaque": stats.get("Attaque", ""),
            "defense": stats.get("Défense", ""),
            "attaque_speciale": stats.get("Attaque Spéciale", ""),
            "defense_speciale": stats.get("Défense Spéciale", ""),
            "vitesse": stats.get("Vitesse", ""),
            "description": description,
            "image_url": image_url
        })

    return resultats

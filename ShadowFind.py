import requests
from bs4 import BeautifulSoup
import sys
import os
import time
import re
from urllib.parse import urlparse

# === Couleurs Matrix ===
R = "\033[1;31m"
G = "\033[1;32m"
Y = "\033[1;33m"
B = "\033[1;34m"
C = "\033[1;36m"
M = "\033[1;35m"
RESET = "\033[0m"

# === Bannière ===
def banner():
    os.system("clear" if os.name == "posix" else "cls")
    print(f"""{G}
 ████████   ███████ ████████ ██   ██   ██ ████████ ████████
██  ██  ██ ██      ██  ██  ██ ██  ██  ██ ██  ██  ██  ██  ██
██      ██ █████   ██      ███████   ██ ██    ███████   
██      ██ ██      ██      ██  ██    ██ ██    ██  ██  ██
██████████ ███████ ██      ██   ██   ██ ██    ████████
{Y}       OSINT Real Info Finder | By ML{RESET}
{M}     Recherche INTERNET TOTALE - 30+ liens • TOUS sites{RESET}
""")

# === Liste des réseaux sociaux (pour l'affichage) ===
SOCIAL_KEYWORDS = [
    "facebook", "fb.", "instagram", "twitter", "x.com", "linkedin",
    "tiktok", "snapchat", "pinterest", "reddit", "tumblr", "flickr",
    "youtube", "youtu.be", "twitch", "discord", "telegram", "whatsapp",
    "vk.com", "ok.ru", "weibo", "t.co", "fb.watch", "instagr.am"
]

# === Recherche DuckDuckGo simplifiée et robuste ===
def search_duckduckgo(query, max_results=20):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "fr,fr-FR;q=0.8,en-US;q=0.5,en;q=0.3",
        "Accept-Encoding": "gzip, deflate",
        "DNT": "1",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1"
    }
    
    params = {
        "q": query,
        "kl": "fr-fr",
        "s": "0",
        "dc": "",
        "v": "l",
        "o": "json",
        "api": "/d.js"
    }
    
    # Utiliser l'URL HTML standard qui fonctionne toujours
    url = "https://html.duckduckgo.com/html/"
    
    try:
        # Faire une requête POST comme le fait le navigateur
        data = {
            "q": query,
            "b": "",
            "kl": "fr-fr"
        }
        
        r = requests.post(url, headers=headers, data=data, timeout=15)
        
        if r.status_code != 200:
            print(f"{Y}[!] Code HTTP: {r.status_code}, tentative avec GET...{RESET}")
            # Fallback en GET
            r = requests.get(url, headers=headers, params={"q": query}, timeout=15)
        
        soup = BeautifulSoup(r.text, "html.parser")
        
        results = []
        
        # Méthode 1: Chercher les liens directs
        for a in soup.find_all("a", href=True, class_=False):
            href = a["href"]
            text = a.get_text().strip()
            
            # Filtrer les liens valides
            if href and href.startswith(("http://", "https://")):
                # Exclure les liens DuckDuckGo et autres indésirables
                if not any(x in href for x in ["duckduckgo.com", "yandex.ru", "google.com/search", "bing.com/search"]):
                    if len(text) > 5:  # Éviter les liens sans texte
                        results.append(href)
        
        # Méthode 2: Chercher dans les résultats classiques
        for result in soup.find_all("div", class_="result"):
            a_tag = result.find("a", href=True)
            if a_tag and a_tag["href"].startswith("http"):
                url = a_tag["href"]
                if not any(x in url for x in ["duckduckgo.com", "yandex.ru"]):
                    results.append(url)
        
        # Méthode 3: Chercher tous les liens externes
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if href.startswith(("http://", "https://")):
                if "duckduckgo.com" not in href and "yandex" not in href:
                    results.append(href)
        
        # Nettoyer et dédupliquer
        unique_results = []
        seen = set()
        
        for url in results:
            # Nettoyer l'URL (enlever les paramètres de tracking)
            clean_url = re.sub(r'&utm_[^&]*', '', url)
            clean_url = re.sub(r'\?utm_[^&]*', '', clean_url)
            
            # Extraire le domaine principal
            try:
                parsed = urlparse(clean_url)
                domain = parsed.netloc.replace('www.', '')
                base_key = f"{domain}{parsed.path}"
                
                if base_key not in seen and domain and len(domain) > 3:
                    seen.add(base_key)
                    unique_results.append(clean_url)
            except:
                continue
            
            if len(unique_results) >= max_results:
                break
        
        return unique_results[:max_results]
    
    except Exception as e:
        print(f"{R}[ERREUR] Problème de connexion : {e}{RESET}")
        return []

# === Détecter si c'est un réseau social ===
def is_social_media(url):
    url_lower = url.lower()
    for keyword in SOCIAL_KEYWORDS:
        if keyword in url_lower:
            return True, keyword.upper()
    return False, "WEB"

# === Recherche TOTALE sur internet ===
def total_internet_search(name):
    all_results = []
    seen_urls = set()
    page = 1
    max_links = 30
    max_pages = 10  # Limite de sécurité
    
    print(f"{C}[INFO] Recherche de {max_links} liens sur TOUT internet...{RESET}\n")
    
    # Différentes variations de recherche pour maximiser les résultats
    search_queries = [
        f'"{name}"',                    # Recherche exacte
        name,                            # Recherche simple
        f'"{name}" site:facebook.com',   # Facebook
        f'"{name}" site:instagram.com',  # Instagram
        f'"{name}" site:twitter.com',    # Twitter
        f'"{name}" site:linkedin.com',   # LinkedIn
        f'"{name}" site:tiktok.com',     # TikTok
        f'"{name}" site:youtube.com',    # YouTube
        f'"{name}" site:reddit.com',     # Reddit
        f'"{name}" site:github.com',     # GitHub
        f'"{name}" site:medium.com',     # Medium
        f'"{name}" site:blogspot.com',   # Blogger
        f'"{name}" site:wikipedia.org',  # Wikipedia
        f'"{name}" site:archive.org',    # Archive.org
        f'"{name}" forum',                # Forums
        f'"{name}" blog',                  # Blogs
        f'"{name}" profile',               # Profils
        f'"{name}" membre',                # Membres
        f'"{name}" utilisateur'            # Utilisateurs
    ]
    
    # Commencer par les recherches les plus prometteuses
    for query_idx, query in enumerate(search_queries):
        if len(all_results) >= max_links or page > max_pages:
            break
            
        print(f"{Y}[RECHERCHE {page}] {query[:50]}...{RESET}")
        
        results = search_duckduckgo(query, max_results=10)
        
        if results:
            new_count = 0
            for url in results:
                if len(all_results) >= max_links:
                    break
                    
                # Vérifier si l'URL est déjà vue
                url_key = re.sub(r'https?://(www\.)?', '', url)
                url_key = re.sub(r'[/?#].*$', '', url_key)
                
                if url_key not in seen_urls:
                    seen_urls.add(url_key)
                    is_social, social_type = is_social_media(url)
                    all_results.append((url, is_social, social_type))
                    new_count += 1
                    
                    # Afficher en temps réel
                    if is_social:
                        print(f"{R}[{social_type}] {url}{RESET}")
                    else:
                        print(f"{G}[+] {url}{RESET}")
            
            print(f"{C}  → {new_count} nouveau(x) lien(s) trouvé(s) ({len(all_results)}/{max_links}){RESET}\n")
        
        page += 1
        time.sleep(1)  # Petit délai entre les requêtes
        
        # Demander à continuer après 10 résultats
        if len(all_results) >= 10 and len(all_results) < max_links:
            cont = input(f"{B}Continuer la recherche ({len(all_results)}/{max_links}) ? (o/n) : {RESET}").lower()
            if cont != "o":
                break
    
    # === Affichage des résultats classés ===
    print(f"\n{C}{'='*60}{RESET}")
    print(f"{G}RÉSULTATS FINAUX - {len(all_results)} liens trouvés sur internet{RESET}")
    print(f"{C}{'='*60}{RESET}\n")
    
    if not all_results:
        print(f"{R}[!] Aucun résultat trouvé pour '{name}'.{RESET}")
        print(f"{Y}Suggestions:{RESET}")
        print(f"  • Vérifiez l'orthographe du nom")
        print(f"  • Essayez avec des variations (prénom nom, pseudo)")
        print(f"  • Utilisez des guillemets pour une recherche exacte")
        return
    
    # Séparer les résultats par catégorie
    social_links = []
    other_links = []
    
    for url, is_social, social_type in all_results:
        if is_social:
            social_links.append((url, social_type))
        else:
            other_links.append((url))
    
    # Afficher les réseaux sociaux
    if social_links:
        print(f"{R}--- RÉSEAUX SOCIAUX ({len(social_links)}) ---{RESET}")
        for url, s_type in social_links:
            print(f"{R}[{s_type}] {url}{RESET}")
        print()
    
    # Afficher les autres sites
    if other_links:
        print(f"{B}--- AUTRES SITES INTERNET ({len(other_links)}) ---{RESET}")
        for i, url in enumerate(other_links[:15], 1):  # Afficher max 15 autres sites
            print(f"{G}[{i}] {url}{RESET}")
        if len(other_links) > 15:
            print(f"{Y}... et {len(other_links)-15} autres sites{RESET}")
    
    # Sauvegarde complète
    if all_results:
        # Nettoyer le nom pour le fichier
        clean_name = re.sub(r'[^\w\-_]', '_', name)
        filename = f"OSINT_{clean_name}_{time.strftime('%Y%m%d_%H%M%S')}.txt"
        
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"RECHERCHE OSINT TOTALE\n")
            f.write(f"======================\n")
            f.write(f"Recherche : {name}\n")
            f.write(f"Date : {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total liens : {len(all_results)}\n\n")
            
            f.write("RÉSEAUX SOCIAUX\n")
            f.write("---------------\n")
            for url, s_type in social_links:
                f.write(f"[{s_type}] {url}\n")
            
            f.write("\nAUTRES SITES\n")
            f.write("------------\n")
            for url in other_links:
                f.write(f"{url}\n")
        
        print(f"\n{G}[✔] Résultats COMPLETS sauvegardés dans {filename}{RESET}")
        print(f"{Y}  → {len(social_links)} réseaux sociaux • {len(other_links)} autres sites{RESET}")

# === Main ===
try:
    banner()
    target = input(f"{B}Entrez le nom ou pseudo à rechercher sur TOUT internet : {RESET}").strip()
    if target:
        total_internet_search(target)
    else:
        print(f"{R}[ERREUR] Vous devez entrer un nom/pseudo !{RESET}")
except KeyboardInterrupt:
    print(f"\n{Y}[INFO] Recherche arrêtée. À bientôt !{RESET}")
    sys.exit()

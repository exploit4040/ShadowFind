
```markdown
🕵️ ShadowFind — OSINT Investigation Tool

ShadowFind est un outil d'investigation en ligne permettant de rechercher en profondeur des informations publiques liées à un nom, un pseudo ou une identité numérique.
Il utilise DuckDuckGo en mode HTML (bypass JavaScript) pour extraire des liens réels et pertinents à travers tout internet, tout en offrant une recherche illimitée et interactive.

🔍 Utilisation typique :

- Enquête sur un pseudo sur Internet
- Recherche d'anciennes traces numériques
- Collecte d'indices pour de l'OSINT éthique ou du pentest social
- Vérification de présence sur les réseaux sociaux
- Recherche de profils oubliés ou archivés

✨ Fonctionnalités

- Recherche intelligente avec requêtes multiples (18 types de recherches différentes)
- Parsing avancé qui récupère uniquement les liens externes pertinents
- Détection automatique des réseaux sociaux (Facebook, Instagram, Twitter, TikTok, LinkedIn, etc.)
- Sauvegarde automatique des résultats dans un fichier texte avec horodatage
- Interface console stylée avec couleurs inspirées de la culture Anonymous/Matrix
- Compatible Linux, Termux (Android) et Windows (via WSL ou Python natif)

📦 Installation

```bash
git clone  https://github.com/exploit4040/ShadowFind.git
cd ShadowFind
pip install requests beautifulsoup4
```

🚀 Utilisation

```bash
python3 ShadowFind.py
```

Puis entrez le nom ou pseudo à rechercher.
L'outil effectuera une recherche approfondie sur tout internet et vous proposera de continuer ou non.

📁 Structure des résultats

Les résultats sont sauvegardés automatiquement dans un fichier texte nommé :

`OSINT_[pseudo]_[date].txt`

Le fichier contient :
- La date et l'heure de la recherche
- Le nombre total de liens trouvés
- Une section dédiée aux réseaux sociaux
- Une section pour tous les autres sites

🎯 Exemple de sortie

```
[RECHERCHE 1] "moname53"...
[FACEBOOK] https://facebook.com/moname53
[INSTAGRAM] https://instagram.com/moname53
[TWITTER] https://twitter.com/moname53
[TIKTOK] https://tiktok.com/@moname53
[+] https://medium.com/@moname53
[+] https://github.com/moname53
```

⚠️ Disclaimer

Cet outil est conçu pour l'OSINT éthique et les enquêtes légales uniquement.
L'auteur ne pourra être tenu responsable d'un usage illégal ou malveillant.

📌 À propos

**Version** : 2.0  
**Développeur** : ML  
**Inspiration** : Culture OSINT, Anonymous, Matrix  
**Objectif** : Rendre la recherche d'informations publiques accessible, puissante et bien organisée.
```

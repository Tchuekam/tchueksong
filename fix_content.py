import os
import glob
import re

html_files = glob.glob("*.html")

nav_links = {
    "Accueil": "index.html",
    "À propos": "a-propos.html",
    "Tarifs": "tarifs.html",
    "Témoignages": "temoignages.html",
    "Contact": "contact.html"
}

for file in html_files:
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()

    # Fix nav links (both navbar and footer)
    # The previous fix_links.py used regex to fix footer links, maybe it messed up.
    # Let's fix them properly.
    
    # 1. Navbar links:
    # <a href="wrong.html" ...>Accueil<span...
    for text, correct_link in nav_links.items():
        # Match <a href="...">text<span...
        pattern = r'(<a\s+href=")[^"]+("\s*[^>]*>)' + re.escape(text) + r'(<span)'
        content = re.sub(pattern, r'\g<1>' + correct_link + r'\g<2>' + text + r'\g<3>', content)
        
        # Match footer links: <a href="...">text</a>
        pattern2 = r'(<a\s+href=")[^"]+("\s*[^>]*>)' + re.escape(text) + r'(</a>)'
        content = re.sub(pattern2, r'\g<1>' + correct_link + r'\g<2>' + text + r'\g<3>', content)
        
    # 2. Update texts to focus on Cameroonian music
    # Instead of just replacing one string, let's inject "de musique camerounaise" in a few strategic places.
    content = content.replace(
        "Musique Personnalisée par IA",
        "Musique Camerounaise par IA"
    )
    content = content.replace(
        "Crée ta chanson personnalisée en quelques clics",
        "Crée ta chanson de musique camerounaise en quelques clics"
    )
    content = content.replace(
        "Offre une expérience musicale unique créée par IA et nos artistes.",
        "Offre une expérience musicale unique créée par IA et nos artistes de musique camerounaise."
    )
    content = content.replace(
        "L'IA et nos artistes créent ta chanson",
        "L'IA et nos artistes camerounais créent ta chanson"
    )
    content = content.replace(
        "Notre intelligence artificielle et nos musiciens talentueux",
        "Notre intelligence artificielle et nos musiciens camerounais talentueux"
    )
    
    # In a-propos
    content = content.replace(
        "Nous transformons tes émotions en musique depuis 2023",
        "Nous transformons tes émotions en musique camerounaise depuis 2023"
    )
    content = content.replace(
        "la création musicale personnalisée accessible à tous",
        "la création de musique camerounaise personnalisée accessible à tous"
    )
    
    # 3. Replace Founder Name
    # Specifically replacing the block containing TCHUEKAMSONG as founder.
    # From: <h4 class="text-white mb-1">TCHUEKAMSONG</h4><p class="text-white/80">Fondateur &amp; Producteur</p>
    # To: <h4 class="text-white mb-1">Tchuekam Loic Rostand</h4><p class="text-white/80">Fondateur &amp; Producteur</p>
    content = content.replace(
        '<h4 class="text-white mb-1">TCHUEKAMSONG</h4><p class="text-white/80">Fondateur &amp; Producteur</p>',
        '<h4 class="text-white mb-1">Tchuekam Loic Rostand</h4><p class="text-white/80">Fondateur &amp; Producteur</p>'
    )
    # Contact pages
    content = content.replace(
        "TCHUEKAMSONG, Fondateur",
        "Tchuekam Loic Rostand, Fondateur"
    )
    # Also just in case there are other places where the founder's name should be replaced:
    content = content.replace(
        "le fondateur TCHUEKAMSONG",
        "le fondateur Tchuekam Loic Rostand"
    )
    
    # 4. Marketing or tariffs? Let's check other mentions.
    # "Notre mission est simple : créer des moments inoubliables à travers la musique."
    content = content.replace(
        "à travers la musique.",
        "à travers la musique camerounaise."
    )

    with open(file, "w", encoding="utf-8") as f:
        f.write(content)

print("Done fixing content.")

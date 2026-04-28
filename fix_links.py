import os
import re
import shutil

base_dir = r"c:\Users\CLINIC\Documents\Downloads\Paule\TEMPLATE\1st client"

files_map = {
    "Personalized Music Creation Platform accuel.html": {
        "new_name": "index.html",
        "old_files_dir": "Personalized Music Creation Platform accuel_files",
        "new_files_dir": "index_files"
    },
    r"a propos\Personalized Music Creation Platform.html": {
        "new_name": "a-propos.html",
        "old_files_dir": r"a propos\Personalized Music Creation Platform_files",
        "new_files_dir": "a-propos_files"
    },
    r"tarrifs\Personalized Music Creation Platform.html": {
        "new_name": "tarifs.html",
        "old_files_dir": r"tarrifs\Personalized Music Creation Platform_files",
        "new_files_dir": "tarifs_files"
    },
    r"temoignages\Personalized Music Creation Platform.html": {
        "new_name": "temoignages.html",
        "old_files_dir": r"temoignages\Personalized Music Creation Platform_files",
        "new_files_dir": "temoignages_files"
    },
    r"contact\Personalized Music Creation Platform.html": {
        "new_name": "contact.html",
        "old_files_dir": r"contact\Personalized Music Creation Platform_files",
        "new_files_dir": "contact_files"
    }
}

nav_items = [
    ("Accueil", "index.html"),
    ("À propos", "a-propos.html"),
    ("Tarifs", "tarifs.html"),
    ("Témoignages", "temoignages.html"),
    ("Contact", "contact.html")
]

for old_path, info in files_map.items():
    full_old_path = os.path.join(base_dir, old_path)
    if not os.path.exists(full_old_path):
        print(f"Skipping {full_old_path}, not found.")
        continue
        
    with open(full_old_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    # Replace navbar buttons with a tags
    for text, target in nav_items:
        # Pattern for button
        pattern = r'<button([^>]*?)>(' + re.escape(text) + r')(<span[^>]*></span>)?</button>'
        def nav_repl(m, tgt=target):
            # Change button to a tag with href
            return f'<a href="{tgt}"{m.group(1)}>{m.group(2)}{m.group(3) or ""}</a>'
        content = re.sub(pattern, nav_repl, content)

    # Fix footer links
    for text, target in nav_items:
        pattern = r'<a\s+href="[^"]*"(.*?>' + re.escape(text) + r'</a>)'
        def footer_repl(m, tgt=target):
            return f'<a href="{tgt}"{m.group(1)}'
        content = re.sub(pattern, footer_repl, content)

    # Fix relative paths to _files directory
    # Old path format could be "./Personalized Music Creation Platform_files/..."
    # or just "Personalized Music Creation Platform_files/..."
    old_dir_name = os.path.basename(info["old_files_dir"])
    new_dir_name = info["new_files_dir"]
    
    # Replace exact mentions
    content = content.replace(f"./{old_dir_name}/", f"./{new_dir_name}/")
    content = content.replace(f"{old_dir_name}/", f"{new_dir_name}/")

    # Move _files directory
    full_old_files_dir = os.path.join(base_dir, info["old_files_dir"])
    full_new_files_dir = os.path.join(base_dir, new_dir_name)
    
    if os.path.exists(full_old_files_dir):
        if not os.path.exists(full_new_files_dir):
            shutil.copytree(full_old_files_dir, full_new_files_dir)
            print(f"Copied {full_old_files_dir} to {full_new_files_dir}")
            
    # Write new HTML file
    new_html_path = os.path.join(base_dir, info["new_name"])
    with open(new_html_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {new_html_path}")

print("Done.")

#Importation des donn�es fournies par M. Chendeb
 
import json
import re
import pandas as pd
import os
dossier_prof = "data_pour_TD_final_2026"
ficher_final = "donnees_anssi.csv"
sous_dossiers = ["alertes", "Avis"]
tous_les_articles = []
print(f"Importation du dossier prof '{dossier_prof}'")
if not os.path.exists(dossier_prof):
    print("ERREUR : Le dossier prof est introuvable !")
else:
    for i in sous_dossiers:
        chemin_dossier = os.path.join(dossier_prof, i)
        if not os.path.exists(chemin_dossier): continue
        print(f"   -> Lecture : {i}...")
        for nom in os.listdir(chemin_dossier):
            if nom.startswith("."): continue
            try:
                path = os.path.join(chemin_dossier, nom)
                with open(path, 'r', encoding='utf-8') as f:
                    txt = f.read()
                cves = list(set(re.findall(r"CVE-\d{4}-\d{4,7}", txt)))
                try:
                    data = json.loads(txt)
                    titre = data.get("title", "Titre Inconnu")
                    description = data.get("description", "Inconnue")
                    date = data.get("pubDate", data.get("date_publication", data.get("date", "Inconnue")))
                    lien = data.get("link", "Inconnu")
                except:
                    titre, description, date, lien = "Erreur JSON", "Inconnue","Inconnue", "Inconnu"

                liste_cves = cves if cves else ["Aucun"]
                type_bul = "Alerte" if i == "alertes" else "Avis"
                for cve in liste_cves:
                    tous_les_articles.append({
                        "Type": type_bul, "Titre": titre, "Description" : description, "Date": date, 
                        "Lien": lien, "CVE": cve
                    })
            except Exception:
                pass

    if tous_les_articles:
        df = pd.DataFrame(tous_les_articles)
        df.to_csv(ficher_final, index=False)
        print(f"Fichier '{ficher_final}' cr�� avec {len(df)} lignes.")
    else:
        print("Aucun article trouv�")
print("test")
print("c'est moi ibrahimaaaa")
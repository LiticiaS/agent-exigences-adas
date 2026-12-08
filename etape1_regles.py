"""
ÉTAPE 1 -- Détecteur d'exigences ambiguës par règles (sans IA)

Idée : une bonne exigence est précise et TESTABLE.
Certains mots rendent une exigence vague : "rapidement", "approprié", "si possible"...
Ce programme lit un fichier d'exigences et signale celles qui contiennent ces mots
ou qui ne contiennent aucune valeur chiffrée mesurable.
"""

import re  # module des "expressions régulières" : sert à chercher des motifs dans du texte

# 1) Liste de mots vagues (on pourra l'enrichir)
MOTS_VAGUES = [
    "rapidement", "le plus vite possible", "approprié", "appropriée", "adéquat",
    "adéquate", "si possible", "correctement", "la plupart", "intuitive",
    "facile", "proche", "proches", "etc", "devrait", "suffisant", "optimal",
]

# 2) Motif qui reconnaît une valeur chiffrée avec une unité (ex : "150 ms", "1,8 s", "95 %")
MOTIF_VALEUR = re.compile(r"\d+([.,]\d+)?\s*(ms|s|m|km/h|%|mm/h)(?!\w)")


def lire_exigences(chemin):
    """Lit le fichier et renvoie une liste de (identifiant, texte)."""
    exigences = []
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            ligne = ligne.strip()
            if not ligne:
                continue  # on saute les lignes vides
            identifiant, texte = ligne.split(":", 1)
            exigences.append((identifiant.strip(), texte.strip()))
    return exigences


def analyser(texte):
    """Renvoie la liste des problèmes trouvés dans une exigence."""
    problemes = []
    texte_min = texte.lower()
    for mot in MOTS_VAGUES:
        if re.search(r"\b" + re.escape(mot) + r"\b", texte_min):
            problemes.append(f"mot vague : « {mot} »")
    if not MOTIF_VALEUR.search(texte):
        problemes.append("aucune valeur mesurable (chiffre + unité) : difficile à tester")
    return problemes


def main():
    exigences = lire_exigences("exigences_adas.txt")
    nb_ambigues = 0
    for identifiant, texte in exigences:
        problemes = analyser(texte)
        if problemes:
            nb_ambigues += 1
            print(f"[AMBIGUË] {identifiant} : {texte}")
            for p in problemes:
                print(f"     -> {p}")
        else:
            print(f"[OK]      {identifiant}")
    print(f"\nRésultat : {nb_ambigues} exigence(s) ambiguë(s) sur {len(exigences)}.")


if __name__ == "__main__":
    main()

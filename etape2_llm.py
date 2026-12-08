"""
ÉTAPE 2 -- Analyse des exigences par un LLM local (Ollama)

Idée : à l'étape 1, les règles ne repèrent que les mots de notre liste.
Ici, on demande à un modèle de langage (LLM) de juger chaque exigence,
d'expliquer pourquoi elle est ambiguë et de proposer une reformulation testable.

Prérequis : Ollama installé et le modèle téléchargé (ollama run llama3.2).
Le programme parle à Ollama par son API locale : http://localhost:11434
"""

import json            # pour lire et écrire du JSON (format de données structuré)
import urllib.request  # pour envoyer une requête HTTP (inclus dans Python, rien à installer)

from etape1_regles import lire_exigences  # on réutilise la fonction de l'étape 1

URL_OLLAMA = "http://localhost:11434/api/chat"
MODELE = "llama3.2"

# ---------------------------------------------------------------------------
# 1) LE PROMPT : c'est ici que se fait le "prompt engineering".
#    On donne au modèle : un RÔLE, des CRITÈRES, un EXEMPLE et le FORMAT de sortie.
# ---------------------------------------------------------------------------
PROMPT_SYSTEME = """Tu es un ingénieur expert en ingénierie des exigences pour les systèmes automobiles ADAS.
Ton travail : dire si une exigence est AMBIGUË ou CLAIRE.

Une exigence est CLAIRE si elle est précise, mesurable et testable :
- elle donne des valeurs chiffrées avec des unités (temps, distance, vitesse, pourcentage...)
- elle précise les conditions (quand, dans quelle situation)
- elle n'utilise pas de mots vagues (rapidement, approprié, si possible, correctement, facile, etc.)

Une exigence est AMBIGUË sinon.

Réponds UNIQUEMENT avec un objet JSON, sans aucun texte autour, au format suivant :
{"ambigue": true ou false,
 "raisons": ["raison 1", "raison 2"],
 "reformulation": "une version précise et testable de l'exigence (vide si elle est déjà claire)"}

Exemple :
Exigence : "Le système doit freiner rapidement."
Réponse : {"ambigue": true,
 "raisons": ["le mot 'rapidement' n'est pas mesurable", "aucune condition de déclenchement"],
 "reformulation": "Le système doit déclencher le freinage en moins de 150 ms après la détection d'un obstacle à moins de 20 m."}
"""


def demander_au_llm(exigence):
    """Envoie une exigence au LLM et renvoie sa réponse sous forme de dictionnaire Python."""
    donnees = {
        "model": MODELE,
        "messages": [
            {"role": "system", "content": PROMPT_SYSTEME},
            {"role": "user", "content": f'Exigence : "{exigence}"'},
        ],
        "format": "json",               # on force le modèle à répondre en JSON
        "stream": False,                # on veut la réponse complète d'un coup
        "options": {"temperature": 0},  # 0 = réponses plus stables, moins "créatives"
    }
    requete = urllib.request.Request(
        URL_OLLAMA,
        data=json.dumps(donnees).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(requete, timeout=300) as reponse:
        resultat = json.loads(reponse.read().decode("utf-8"))

    texte = resultat["message"]["content"]  # le texte produit par le modèle
    try:
        return json.loads(texte)            # on transforme le texte JSON en dictionnaire
    except json.JSONDecodeError:
        # Le modèle n'a pas respecté le format : on le signale au lieu de planter
        return {"ambigue": None, "raisons": ["réponse illisible du modèle"], "reformulation": texte}


def main():
    exigences = lire_exigences("exigences_adas.txt")
    resultats = []
    for identifiant, texte in exigences:
        print(f"Analyse de {identifiant}...")
        analyse = demander_au_llm(texte)
        analyse["id"] = identifiant
        analyse["exigence"] = texte
        resultats.append(analyse)

        statut = "AMBIGUË" if analyse.get("ambigue") else "OK"
        print(f"  [{statut}] {texte}")
        for raison in analyse.get("raisons", []):
            print(f"     -> {raison}")
        if analyse.get("reformulation"):
            print(f"     Proposition : {analyse['reformulation']}")
        print()

    # On sauvegarde tous les résultats dans un fichier JSON (utile pour l'étape 4 : l'évaluation)
    with open("resultats_etape2.json", "w", encoding="utf-8") as f:
        json.dump(resultats, f, ensure_ascii=False, indent=2)

    nb = sum(1 for r in resultats if r.get("ambigue"))
    print(f"Résultat : le LLM juge {nb} exigence(s) ambiguë(s) sur {len(resultats)}.")
    print("Détails enregistrés dans resultats_etape2.json")


if __name__ == "__main__":
    main()

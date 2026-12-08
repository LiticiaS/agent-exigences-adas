# Agent IA d'analyse d'exigences ADAS

Projet personnel en cours : un agent d'intelligence artificielle qui lit les exigences d'un système d'aide à la conduite (ADAS) et repère celles qui sont ambiguës ou difficiles à tester.

## Pourquoi ce projet ?
Un système ADAS (freinage d'urgence, régulateur de vitesse adaptatif, maintien dans la voie...) est décrit par des milliers d'exigences. Une exigence vague comme « le système doit freiner rapidement » ne peut pas être testée. Ce projet explore comment l'IA générative peut aider les ingénieurs à détecter ces exigences et à proposer une reformulation précise.

## Avancement
- [x] **Étape 1** : détecteur par règles (mots vagues, absence de valeur mesurable) -- `etape1_regles.py`
- [x] **Étape 2** : analyse de chaque exigence par un LLM local (Ollama, llama3.2) avec une réponse structurée en JSON -- `etape2_llm.py`
- [ ] **Étape 3** : agent IA qui utilise des outils (vérification, reformulation, génération de cas de test)
- [ ] **Étape 4** : évaluation de la qualité de l'agent et limitation des hallucinations

## Lancer le projet
```bash
python etape1_regles.py   # étape 1 : règles
ollama pull llama3.2      # une seule fois : télécharge le modèle
python etape2_llm.py      # étape 2 : analyse par le LLM (résultats dans resultats_etape2.json)
```

## Premières observations (étape 2)
- Le LLM juge 7 exigences ambiguës sur 15, contre 8 pour les règles : il a manqué REQ-012 (« obstacles proches », « de manière adéquate »).
- Il reformule bien la plupart des exigences vagues, mais il recopie parfois les chiffres de l'exemple du prompt (150 ms, 20 m) ou garde des mots vagues dans sa reformulation (« correctement », « devrait »).
- Conclusion : le LLM est utile mais pas fiable seul. L'étape 3 combinera règles et LLM dans un agent, et l'étape 4 mesurera sa qualité.
Le fichier `exigences_adas.txt` contient 15 exemples d'exigences ADAS, certaines précises, d'autres volontairement vagues.

## Technologies
Python, expressions régulières, LLM local avec Ollama (llama3.2), prompt engineering, sortie JSON.

## Auteure
Liticia Satour -- Étudiante en Master 2 Intelligent Communicating Systems, Université de Rennes

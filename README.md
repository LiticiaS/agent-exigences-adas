# Agent IA d'analyse d'exigences ADAS

Projet personnel en cours : un agent d'intelligence artificielle qui lit les exigences d'un système d'aide à la conduite (ADAS) et repère celles qui sont ambiguës ou difficiles à tester.

## Pourquoi ce projet ?
Un système ADAS (freinage d'urgence, régulateur de vitesse adaptatif, maintien dans la voie...) est décrit par des milliers d'exigences. Une exigence vague comme « le système doit freiner rapidement » ne peut pas être testée. Ce projet explore comment l'IA générative peut aider les ingénieurs à détecter ces exigences et à proposer une reformulation précise.

## Avancement
- [x] **Étape 1** : détecteur par règles (mots vagues, absence de valeur mesurable) -- `etape1_regles.py`
- [ ] **Étape 2** : analyse de chaque exigence par un LLM local (Ollama) avec une réponse structurée en JSON
- [ ] **Étape 3** : agent IA qui utilise des outils (vérification, reformulation, génération de cas de test)
- [ ] **Étape 4** : évaluation de la qualité de l'agent et limitation des hallucinations

## Lancer le projet
```bash
python etape1_regles.py
```
Le fichier `exigences_adas.txt` contient 15 exemples d'exigences ADAS, certaines précises, d'autres volontairement vagues.

## Technologies
Python, expressions régulières, LLM local avec Ollama (étapes suivantes).

## Auteure
Liticia Satour -- Étudiante en Master 2 Intelligent Communicating Systems, Université de Rennes

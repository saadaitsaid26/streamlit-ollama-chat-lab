# ENSET Chatbot — LLMs locaux avec Ollama

Application Streamlit pour dialoguer avec des modèles de langage exécutés localement via
Ollama, comparer deux modèles sur une même question et suivre les mesures de génération
(temps, débit, TTFT et ressources matérielles).

## Fonctionnalités

- Conversation en streaming avec le modèle sélectionné.
- Gestion de plusieurs conversations dans une même session.
- Export des conversations en TXT et en JSON.
- Comparaison de deux modèles avec la même question et les mêmes paramètres.
- Mesures réelles : temps de réponse, tokens, tokens/s, TTFT, CPU, RAM et GPU NVIDIA
  lorsque `nvidia-smi` est disponible.
- Étude reproductible sur cinq tâches : concept, raisonnement, code Python, synthèse et
  traduction.

## Structure du projet

```text
.
├── app.py                    # Interface Streamlit
├── llm_lab/
│   ├── client.py             # Appels Ollama, streaming et mesures
│   └── benchmark.py          # Protocole d'évaluation reproductible
├── tests/
│   └── test_app.py           # Tests fonctionnels de l'interface
├── reference/
│   └── original_chatbot.py   # Script de départ conservé comme référence
├── data/
│   └── results/              # Résultats de l'étude (JSON et CSV)
├── .streamlit/
│   └── config.toml           # Thème de l'application
├── requirements.txt
└── README.md
```

## Installation

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
ollama pull llama3.2
ollama pull qwen:0.5b
```

Ollama doit être démarré (application Ollama ou `ollama serve`).

## Lancer l'application

```powershell
.venv\Scripts\python -m streamlit run app.py
```

Ouvrir ensuite l'adresse locale affichée par Streamlit. Les conversations restent
disponibles pendant la session ; les exports TXT et JSON permettent de les conserver.

## Reproduire l'étude

```powershell
.venv\Scripts\python -m llm_lab.benchmark
```

Le script interroge les deux modèles avec cinq questions, dans un contexte neuf, après
échauffement. Il écrit les réponses brutes, les conditions matérielles, le tableau CSV et
les graphiques dans `data/results/`.

Les deux modèles sont exécutés successivement avec des paramètres identiques. Les mesures
CPU/RAM concernent le système entier. Le TTFT correspond au premier fragment de texte reçu
côté client. Le débit est calculé avec `eval_count / eval_duration × 10^9`, conformément à
l'API Ollama : <https://github.com/ollama/ollama/blob/main/docs/api.md>.

## Tests

```powershell
.venv\Scripts\python -m unittest discover -s tests -v
```

Les tests couvrent la gestion des conversations et les exports, la comparaison à
paramètres identiques, les erreurs de génération, l'absence du service Ollama et l'absence
de modèles installés.

## Auteur

saadaitsaid26 — ENSET.

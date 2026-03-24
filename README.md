# Pokédex Web App

Application web Pokédex construite avec **Flask** et l'API [PokéAPI](https://pokeapi.co/). Elle permet de parcourir la liste des Pokémon, de rechercher un Pokémon par nom et de consulter ses détails.

## Fonctionnalités

- Affichage de la liste des Pokémon avec leurs sprites
- Recherche par nom
- Page de détail avec le type et l'image du Pokémon

## Technologies

- **Python 3** / **Flask**
- **PokéAPI** (API REST)
- HTML / CSS

## Structure du projet

```
pokedex-web-app/
├── app.py              # Application Flask (routes, filtres, appels API)
├── static/
│   └── styles.css      # Feuille de styles (thème sombre)
├── templates/
│   ├── index.html      # Page d'accueil (liste + recherche)
│   └── detail.html     # Page de détail d'un Pokémon
└── README.md
```

## Prérequis

- Python 3.8+
- pip

## Installation

```bash
# Cloner le dépôt
git clone <url-du-repo>
cd pokedex-web-app

# Créer un environnement virtuel (recommandé)
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows

# Installer les dépendances
pip install flask requests
```

## Lancement

```bash
python app.py
```

L'application est accessible sur [http://localhost:5000](http://localhost:5000).

## Aperçu

| Page d'accueil | Recherche |
|---|---|
| Liste des 20 premiers Pokémon avec sprites | Filtrage en temps réel par nom |

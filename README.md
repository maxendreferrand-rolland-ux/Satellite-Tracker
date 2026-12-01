# Satellite Tracker

Suivi en temps réel des stations spatiales à partir de données orbitales réelles.

Le projet est découpé en deux parties :
- **un serveur Python** qui récupère les données orbitales et calcule la position des satellites
- **un client Java (JavaFX)** qui affichera les satellites sur une carte du monde *(à venir)*

> Projet en cours de développement

## Fonctionnalités actuelles

- Téléchargement des données orbitales (TLE) des stations spatiales depuis [CelesTrak](https://celestrak.org)
- Calcul de la position actuelle d'un satellite : latitude, longitude et altitude
- Affichage de la position de l'ISS et de la station spatiale chinoise Tiangong
- Mise en cache des données orbitales : le fichier n'est retéléchargé que s'il a plus d'un jour
- - Prédiction des passages de l'ISS au-dessus de Rodez sur les 24 prochaines heures (lever, culmination et coucher), en heure française

## Comment ça marche ?

Un **TLE** (*Two-Line Element*) est un format qui décrit l'orbite d'un satellite en deux lignes de données (inclinaison, excentricité, nombre de révolutions par jour…). CelesTrak publie gratuitement ces données, mises à jour régulièrement.

À partir d'un TLE, la librairie [Skyfield](https://rhodesmill.org/skyfield/) utilise le modèle de propagation **SGP4** pour calculer la position du satellite à n'importe quel instant, puis la convertit en coordonnées géographiques.

Les TLE perdent en précision avec le temps (frottement atmosphérique, manœuvres de correction d'orbite), mais CelesTrak limite les téléchargements trop fréquents. Le programme utilise donc un cache : les données sont stockées localement et ne sont retéléchargées que lorsqu'elles ont plus d'un jour.

Pour prédire les passages, le programme cherche les instants où le satellite franchit 10° de hauteur au-dessus de l'horizon (en dessous, il est généralement masqué par le relief ou les bâtiments). Chaque passage est décrit par trois instants : le lever, la culmination (point le plus haut dans le ciel) et le coucher. Les passages incomplets au début ou à la fin de la période de recherche sont ignorés.

## Technologies

| Partie | Technologies |
|---|---|
| Serveur | Python, Skyfield |
| Client | Java, JavaFX *(à venir)* |

## Structure du projet

```
satellite-tracker/
├── serveur/
│   ├── tracker/
│   │   ├── donnees.py      # récupération des TLE et affichage des positions
│   │   ├── calculs.py      # calcul des positions et des passages
│   │   └── api.py
│   ├── tests/
│   └── requirements.txt
├── client/
└── README.md
```

## Installation

```bash
git clone https://github.com/maxendreferrand-rolland-ux/satellite-tracker.git
cd satellite-tracker/serveur
python -m venv .venv
```

Activation de l'environnement virtuel :

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (Git Bash)
source .venv/Scripts/activate

# Linux / macOS
source .venv/bin/activate
```

Installation des dépendances :

```bash
pip install -r requirements.txt
```

## Utilisation

Depuis le dossier `serveur/`, avec l'environnement virtuel activé :

```bash
python -m tracker.donnees
```

Exemple de sortie :

```
ISS (ZARYA)
Latitude : 50.97
Longitude : 58.23
Altitude : 426.65 km

CSS (TIANHE)
Latitude : -15.35
Longitude : 159.71
Altitude : 385.65 km
```

```
Passages de l'ISS au-dessus de Rodez (24 h, heure UTC) :
Lever 12:00 | Culmination 12:03 | Coucher 12:05
Lever 13:36 | Culmination 13:39 | Coucher 13:43
Lever 15:14 | Culmination 15:17 | Coucher 15:19
Lever 16:51 | Culmination 16:54 | Coucher 16:57
Lever 18:28 | Culmination 18:31 | Coucher 18:34
Lever 20:06 | Culmination 20:07 | Coucher 20:09
```

## Tests

Depuis le dossier `serveur/`, avec l'environnement virtuel activé :

```bash
python -m pytest
```

Les tests vérifient la cohérence physique des positions calculées (par exemple, la latitude de l'ISS ne peut pas dépasser l'inclinaison de son orbite, ≈ 51,6°) ainsi que le regroupement des événements en passages, y compris les cas limites.

## Feuille de route

- [x] Récupération des TLE et calcul de la position des stations spatiales
- [x] Mise en cache des données 
- [x] Tests unitaires (pytest)
- [x] Prédiction des passages visibles au-dessus d'un lieu donné
- [ ] Visibilité des passages à l'œil nu et affichage en heure française
- [ ] API REST avec FastAPI
- [ ] Client JavaFX : liste des satellites
- [ ] Carte du monde avec positions en temps réel
- [ ] Trace au sol des orbites
- [ ] Intégration continue avec GitHub Actions

## Sources des données

Données orbitales fournies par [CelesTrak](https://celestrak.org).

## Auteur

**Maxendre Ferrand-Rolland**, étudiant en BUT Informatique à l'IUT de Rodez

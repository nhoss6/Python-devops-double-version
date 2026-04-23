# Todo List - Deux containers Python (3.9 & 3.12)

Petite application Flask de todo list, qui tourne dans **deux containers
Docker en parallèle**, chacun avec une version différente de Python. Pratique
pour comparer le comportement entre Python 3.9 et Python 3.12.

## Structure

```
todo-project/
├── app/
│   ├── app.py             # Application Flask (todo list)
│   └── requirements.txt   # Dépendances Python
├── docker/
│   ├── Dockerfile.py39    # Image basée sur python:3.9-slim
│   └── Dockerfile.py312   # Image basée sur python:3.12-slim
├── docker-compose.yml     # Orchestration des 2 services
├── .dockerignore
└── README.md
```

## Démarrer

À la racine du projet :

```bash
docker compose up --build
```

Cela construit les deux images puis lance les deux containers.

| Container     | Version Python | URL locale              |
|---------------|----------------|-------------------------|
| `todo-py39`   | 3.9            | http://localhost:5009   |
| `todo-py312`  | 3.12           | http://localhost:5012   |

Sur la page d'accueil, un badge indique la version Python qui sert la requête.
Chaque container a son propre stockage en mémoire — les todos d'un container
ne sont pas partagées avec l'autre, ce qui permet de bien voir qu'on
interagit avec deux runtimes distincts.

## Endpoints

- `GET /` — interface web (formulaire d'ajout, liste, boutons)
- `GET /api/todos` — liste JSON de toutes les todos + version Python
- `GET /api/health` — healthcheck
- `POST /add` — ajouter une todo (form `text`)
- `POST /toggle/<id>` — basculer l'état fait/à faire
- `POST /delete/<id>` — supprimer une todo

Exemple en ligne de commande :

```bash
curl http://localhost:5009/api/health
curl http://localhost:5012/api/health
```

## Arrêter

```bash
docker compose down
```

## Lancer un seul container

```bash
docker compose up todo-py39       # uniquement Python 3.9
docker compose up todo-py312      # uniquement Python 3.12
```

## Sans docker-compose

```bash
# Construire
docker build -f docker/Dockerfile.py39  -t todo-app:py3.9  .
docker build -f docker/Dockerfile.py312 -t todo-app:py3.12 .

# Lancer
docker run --rm -p 5009:5000 todo-app:py3.9
docker run --rm -p 5012:5000 todo-app:py3.12
```

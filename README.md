# 📄 Dossier de Consultation : Supervision Applicative

## 1. Contexte et Objectifs

Ce projet vise à fournir une stack complète de **supervision applicative** pour monitorer la santé, les performances et les logs d'une application Python (FastAPI). La solution repose sur des standards industriels open-source pour garantir robustesse, évolutivité et facilité d'intégration.

### Objectifs Principaux
*   **Collecte de Métriques** : Suivi des temps de réponse, taux d'erreurs et disponibilité.
*   **Centralisation des Logs** : Agrégation des logs conteneurisés pour analyse.
*   **Visualisation** : Dashboards graphiques exploitables pour le pilotage.
*   **Alerting** : Détection proactive des incidents (latence élevée, chutes de service).

---

## 2. Architecture Technique

La solution est orchestrée via **Docker Compose** et se compose des services suivants :

| Service | Rôle | Port Interne | Port Externe |
| :--- | :--- | :--- | :--- |
| **App (FastAPI)** | Application métier exposant des métriques Prometheus (`/metrics`) et une API REST. | 8000 | `8000` |
| **Prometheus** | Serveur de collecte de métriques (Time Series Database). Scrape les métriques de l'App toutes les 5s. | 9090 | `9090` |
| **Loki** | Système d'agrégation de logs optimisé pour Grafana. Reçoit les flux de logs envoyés par Promtail. | 3100 | `3100` |
| **Promtail** | Agent de collecte de logs. Lit les logs des conteneurs Docker et les pousse vers Loki. | 9080 | - |
| **Grafana** | Interface de visualisation unifiée. Interroge Prometheus et Loki pour afficher courbes et logs. | 3000 | `3000` |

### Flux de Données
1.  **Métriques** : `App` -> expose `/metrics` -> `Prometheus` (pull) -> `Grafana` (query).
2.  **Logs** : `App (stdout)` -> `Docker Socket` -> `Promtail` (tail) -> `Loki` (push) -> `Grafana` (query).

---

## 3. Pré-requis

*   **Docker Desktop** (ou Docker Engine + Docker Compose) installé et lancé.
*   **Python 3.9+** (optionnel, pour lancer le script de simulation hors conteneur).

---

## 4. Guide d'Installation et de Démarrage

### 4.1. Récupération des sources
Si ce n'est pas déjà fait, clonez le dépôt ou téléchargez les sources dans un dossier local.

### 4.2. Lancement de la Stack
Ouvrez un terminal à la racine du projet et exécutez la commande suivante pour construire et lancer tous les services en arrière-plan :

```bash
docker-compose up -d --build
```

> **Note** : Le téléchargement des images Docker (Grafana, Loki, Prometheus, Python) peut prendre quelques minutes lors du premier lancement.

### 4.3. Vérification du Déploiement
Vérifiez que tous les conteneurs sont actifs (Status `Up`) :

```bash
docker-compose ps
```

---

## 5. Guide d'Utilisation

### 5.1. Accès à l'Application
L'API est accessible localement. Vous pouvez vérifier son état de santé :
*   Endpoint Health : [http://localhost:8000/api/v1/health](http://localhost:8000/api/v1/health)
*   Réponse attendue : `{"status": "ok"}`

### 5.2. Accès à la Supervision (Grafana)
Le tableau de bord est accessible via votre navigateur.

*   **URL** : [http://localhost:3000](http://localhost:3000)
*   **Identifiants par défaut** :
    *   Utilisateur : `admin`
    *   Mot de passe : `admin` (vous serez invité à le changer, vous pouvez "skipper").

Une fois connecté, allez dans **Dashboards > General > Supervision Applicative - Gouvernance**.

### 5.3. Simulation de Trafic
Pour voir le dashboard s'animer, un script de test est fourni (`test_poc.py`). Il simule des utilisateurs appelant l'API de manière aléatoire (succès, erreurs 404/500).

**Pré-requis** : Avoir installé la librairie `requests` (`pip install requests`).

**Lancer la simulation :**
```bash
python test_poc.py
```
*(Laissez tourner ce script dans un terminal dédié pour générer de la donnée en continu).*

---

## 6. Détails des Indicateurs et Alertes

### Métriques Clés (KPIs)
*   **RPS (Requests Per Second)** : Charge instantanée sur l'application.
*   **Latence Moyenne** : Temps de réponse moyen des requêtes.
*   **Taux d'Erreurs** : Pourcentage de réponses 4xx (client) et 5xx (serveur).
*   **Disponibilité (Up/Down)** : Statut binaire du service.

### Règles d'Alerte (Alerting)
Les alertes sont configurées dans `prometheus/alert_rules.yml` et visibles dans Grafana :
1.  **InstanceDown** : Déclenchée si l'application est inaccessible plus d'une minute.
2.  **HighErrorRate** : Déclenchée si > 5% des requêtes sont des erreurs 5xx.
3.  **HighLatency** : Déclenchée si la latence moyenne dépasse 500ms.

---

## 7. Structure du Projet

```
.
├── app/                    # Code source de l'application (FastAPI)
│   ├── main.py             # Point d'entrée et instrumentation
│   ├── Dockerfile          # Définition de l'image Docker de l'app
│   └── requirements.txt    # Dépendances Python
├── grafana/                # Configuration Grafana (Provisioning)
│   └── provisioning/
│       ├── dashboards/     # Définition des dashboards JSON
│       └── datasources/    # Connexion à Prometheus et Loki
├── prometheus/             # Configuration Prometheus
│   ├── prometheus.yml      # Cibles de scraping
│   └── alert_rules.yml     # Règles d'alerting
├── promtail/               # Configuration Promtail
│   └── config.yml          # Pipeline de collecte des logs Docker
├── docker-compose.yml      # Orchestration de tous les services
└── test_poc.py             # Script de génération de trafic (Load Test)
```

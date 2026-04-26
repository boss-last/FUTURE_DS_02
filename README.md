# FUTURE_DS_02 — Analyse de la Rétention & du Churn
### Développé par : BAMBA AMARA CHRISTIAN
**Track : Data Science & Analytics**

---

## 🎯 Présentation du Projet
Ce projet vise à comprendre les mécanismes de désabonnement (churn) au sein d'une plateforme SaaS et à proposer des solutions basées sur les données pour améliorer la rétention. En tant qu'analyste, j'ai exploré les comportements de **2 000 clients** sur une période de 24 mois.

---

## 🛠️ Ce que j'ai réalisé (Méthodologie)

Pour mener à bien cette analyse, j'ai suivi une démarche structurée en 4 étapes clés :

### 1. Préparation et Nettoyage des Données
- **Collecte** : Organisation des données clients (ID, date d'inscription, plan, région).
- **Ingénierie des variables** : Création de métriques comme la **Tenure** (durée de vie en mois) et le score d'activité basé sur le dernier login.
- **Nettoyage** : Traitement des valeurs aberrantes dans les tickets de support et vérification de la cohérence des dates.

### 2. Analyse Exploratoire (EDA)
- **Segmentation** : Analyse du taux de churn par type de plan (Basic, Pro, Enterprise).
- **Analyse Comportementale** : Corrélation entre le nombre de tickets de support ouverts et la probabilité de départ.
- **Répartition Géographique** : Identification des régions générant le plus de revenus récurrents (MRR).

### 3. Analyse de la Rétention
- **Analyse de Cohortes** : Observation de la distribution de la durée de vie pour identifier le "moment critique" (pic de churn entre le 3ème et le 6ème mois).
- **Identification des Moteurs de Churn** : Mise en évidence que l'inactivité (>30 jours) est le premier signal d'alerte.

### 4. Visualisation et Recommandations
- **Dashboarding** : Création d'un tableau de bord visuel avec Python (Matplotlib/Seaborn) pour présenter les KPIs aux décideurs.
- **Stratégie** : Formulation de recommandations actionnables (campagnes de réactivation, optimisation de l'onboarding).

---

## 📊 Résultats & Insights Clés
- **Taux de Churn Global** : **42.55%** (Un signal fort pour revoir la proposition de valeur du plan Basic).
- **Point de Rupture** : Les clients du plan **Basic** ont 2x plus de chances de churner que ceux du plan Enterprise.
- **Alerte Précoce** : Un client ayant plus de **5 tickets support** non résolus est une cible prioritaire pour une intervention de l'équipe Success.

---

## 📁 Structure du Projet
```
FUTURE_DS_02/
│
├── 📊 Visualisations/
│   └── FUTURE_DS_02_dashboard_retention.png  ← Dashboard complet
│
├── 🐍 Python/
│   └── FUTURE_DS_02_analyse.py               ← Script d'analyse complet
│
├── 📂 Data/
│   └── FUTURE_DS_02_donnees_clients.csv      ← Dataset utilisé
│
├── 📋 Rapport/
│   └── RAPPORT_RETENTION_CLIENT.md           ← Analyse stratégique détaillée
│
└── README.md
```

---
*Projet réalisé par BAMBA AMARA CHRISTIAN dans le cadre du programme Future Interns 2026.*

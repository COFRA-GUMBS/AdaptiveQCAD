# Adaptive QCAD  
*Adaptive Quantile Regression Forest-based Contextual Anomaly Detection*


![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

Adaptive QCAD est une version améliorée de l’algorithme **QCAD** (Quantile Regression Forest-based Contextual Anomaly Detection), introduit initialement par Li & Van Leeuwen (2023).  
Ce dépôt contient l’implémentation complète permettant :

- d’obtenir un **voisinage contextuel dynamique** via clustering,
- d’estimer **automatiquement le nombre d’anomalies** (aucun `m` à définir),
- de reproduire les expériences présentées dans l’article [**EGC 2026**](https://conferences.sigappfr.org/egc2026/).

---

## 🚀 Fonctionnalités principales

### ✓ Voisinage dynamique  
Contrairement à QCAD qui utilise un `k` fixe, Adaptive QCAD génère automatiquement des groupes de contexte via **K-means + elbow method**, ce qui permet une taille de voisinage variable et mieux adaptée à la distribution réelle des données.

### ✓ Seuil d’anomalie automatique  
Le nombre d’anomalies n’a plus besoin d’être connu :  
Adaptive QCAD détecte automatiquement la **queue des scores** (méthode **Kneedle**) puis identifie la coupure optimale via le **plus grand saut relatif**.

### ✓ Compatible avec les jeux de données tabulaires  
Fonctionne sur des données mixtes (numériques + catégorielles) via la distance de Gower.

---

## 🧩 Installation

### 1. Créer l’environnement  
Sur Windows :

```bat
setup_clustering_env.bat
setup_env.bat
```

### 2. Lancer le pipeline complet

> ⚠️ Important : **ne jamais lancer `adaptiveQCAD.py` directement** avant avoir exécuté le pipeline.

```bash
python Codes/run_pipeline.py
```

### 3. Lancer Adaptive QCAD

```bash
python Codes/adaptiveQCAD.py
```

Les résultats seront automatiquement générés dans :

```
Results/
```

---

## 📊 Résultats

Les sorties incluent :

* les scores d’anomalies,
* la position du coude (Kneedle),
* la détection automatique des anomalies,
* les métriques de performance,
* des visualisations complémentaires.

Toutes les figures, tables et logs sont accessibles dans le dossier **Results/**.

---

## 📚 Référence scientifique

Ce dépôt accompagne l’article accepté à :

**EGC 2026 — QCAD adaptatif pour la détection d’anomalies contextuelles avec les forêts de régression quantile**

Veuillez citer l’article si vous utilisez cette implémentation dans un travail scientifique.

---

## 📝 Licence

Le projet est diffusé sous licence ouverte (voir fichier `LICENSE` dans Documentation).

---

## 🏅 Crédits

🔗 **Dépôt GitHub original :** [QCAD](https://github.com/ZhongLIFR/QCAD)

📄 **Article de référence :**
**Li, Z. & Van Leeuwen, M. (2023).** *Explainable Contextual Anomaly Detection Using Quantile Regression Forests.*

---


## 👤 Auteur

**Gauderic Gumbs**  
Doctorant ISEP / Gendarmerie Nationale  
2023–2026

---

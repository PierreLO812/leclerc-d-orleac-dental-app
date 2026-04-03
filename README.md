# Tooth-Vibe - Logiciel Dentaire du Futur 🦷⚡

**Tooth-Vibe** est une application dentaire innovante permettant de faciliter le diagnostic et le suivi patient grâce à l'intelligence artificielle locale (LLM - Ministral/GGUF) et à la visualisation 3D haute performance (STL/OBJ).

Conçu par **Leclerc d'Orléac**, cet outil permet d'automatiser les réflexions cliniques et de conserver un historique numérique interactif de chaque dent.

## 🌟 Fonctionnalités Clés

- **💻 Interface Médicale Moderne** : Développée avec Flet (Python/Flutter) pour un dégradé turquoise/cyan apaisant et une ergonomie fluide.
- **🦷 Schéma Dentaire Interactif** : Sélectionnez une dent par simple clic pour visualiser son historique ou lui attribuer un acte diagnostic.
- **🤖 IA Clinique Locale** : Intégration de modèles GGUF (Ministral-3 par défaut) pour une aide au diagnostic sans envoyer de données patient dans le cloud (100% Hors-ligne / Privacy-first).
- **📂 Gestion STL/3D** : Lecteur 3D intégré pour visualiser les empreintes optiques (scans STL/OBJ) avec accélération matérielle.
- **📄 Dossier Patient Persistant** : Sauvegarde automatique des historiques cliniques dans une base de données JSON optimisée.

## 🛠️ Installation

1. **Clonage du projet** :
   ```bash
   git clone https://github.com/PierreLO812/leclerc-d-orleac-dental-app.git
   cd leclerc-d-orleac-dental-app
   ```

2. **Installation des dépendances** :
   ```bash
   pip install -r requirements.txt
   ```
   *Note : sur Windows, `llama-cpp-python` peut nécessiter les Build Tools C++ ou un index spécifique pour les roues binaires.*

3. **Modèle IA** :
   Placez votre fichier GGUF dans le dossier `gguf/`. Le logiciel est configuré pour `Ministral-3-14B-Instruct-2512-Q3_K_M.gguf`.

## 🚀 Lancement

Lancez l'application avec :
```bash
python main.py
```

## 📖 Documentation Complète

- [Guide Utilisateur (USERGUIDE.md)](./USERGUIDE.md) : Apprendre à utiliser les fonctions cliniques.
- [Architecture Technique (ARCHITECTURE.md)](./ARCHITECTURE.md) : Détails sur la couche MVC et l'IA.

---
© 2026 Tooth-Vibe - Développé pour l'excellence clinique.

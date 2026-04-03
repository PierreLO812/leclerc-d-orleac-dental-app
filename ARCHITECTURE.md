# Architecture Technique - Tooth-Vibe 🏛️💻

L'architecture de l'application Tooth-Vibe suit un modèle **MVC/M-V-VM** simplifié pour garantir la robustesse, la rapidité et l'évolutivité. 

## 1. Structure Globale
L'application est décomposée en plusieurs modules spécialisés :

- **`main.py`** : Point d'entrée de l'application (Flet). Initialise la fenêtre, le thème, et relie les couches logiques et visuelles. 
- **`app_state.py`** (State Manager) : Centralise l'état actuel de l'application (patient sélectionné, dent active, etc.) et gère la synchronisation entre les composants UI.
- **`database.py`** (Data Layer) : Gère la persistance des données persistantes via un fichier JSON unique. Assure le stockage des patients, des historiques cliniques par dent et des scans 3D associés.
- **`llm_service.py`** (AI Layer) : Encapsule la logique d'inférence locale (llama-cpp-python). Gère le chargement paresseux (lazy loading) du modèle GGUF et la construction des prompts.
- **Dossier `ui/`** (View Layer) : Regroupe les composants Flet (widgets) autonomes :
  - `jaw_view.py` : Schéma dentaire interactif.
  - `clinical_panel.py` : Dossier patient, sélection de la dent et rendu IA.
  - `stl_panel.py` : Gestionnaire de scans 3D avec viewer externe (`trimesh`).

## 2. Inférence de l'IA (IA Locale / GGUF)
Le service LLM est configuré pour charger des modèles au format **GGUF**. 
- **Privacy-first** : Aucune communication HTTP/API vers OpenAI, Anthropic ou Google n'est effectuée. Tout le calcul est local.
- **Inférence asynchrone** : Pour éviter que l'interface utilisateur ne "gèle" (freeze) pendant la génération du texte par le modèle (qui peut être gourmand en calcul), l'inférence est lancée sur un **thread séparé** via `threading.Thread`.

## 3. Visualisation 3D (STL)
L'affichage des scans 3D utilise la bibliothèque **Trimesh**. 
- Le viewer est déporté dans un processus séparé `mesh.show(viewer='gl')` pour profiter de l'accélération matérielle OpenGL sans alourdir le moteur de rendu Flet. 

## 4. Persistance des Données
Les données sont stockées au format JSON dans `patients.json`. 
Structure simplifiée d'une fiche patient :
```json
{
  "patients": {
    "uuid-xxx": {
      "name": "Prénom Nom",
      "created_at": "2026-04-03",
      "teeth": {
        "11": {
          "pathologies": ["Carie"],
          "history": [ { "type": "Carie", "ai_advice": "...", "date": "..." } ]
        }
      },
      "scans": [ { "name": "Scan 1", "filepath": "..." } ]
    }
  }
}
```

---
© 2026 - Tooth-Vibe Architecture documentation.

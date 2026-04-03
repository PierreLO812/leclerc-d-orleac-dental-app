# Tooth-Vibe : Logiciel Dentaire Nouvelle Génération

Bienvenue dans votre projet **Tooth-Vibe** ! Voici les instructions étape par étape pour configurer, comprendre et exécuter l'application.

## 1. Installation des dépendances

Avant de lancer l'application, vous devez installer les bibliothèques requises. Ouvrez un terminal (ou l'invite de commande) dans le dossier de votre projet (`ToothVibe/`) et tapez la commande suivante :

```shell
pip install -r requirements.txt
```

*(Cela installera le framework d'interface graphique `flet` ainsi que `llama-cpp-python` pour le modèle d'IA local).*

---

## 2. Configuration du Modèle d'IA Local (.gguf)

Vous avez mentionné que vous disposez d'un fichier `.gguf` (par exemple un modèle *Dolphin*) et que le dossier `gguf` est déjà créé. Voici comment le configurer :

1. **Placez votre fichier `.gguf`** à l'intérieur du dossier `gguf/` qui se trouve à la racine de votre projet.
2. **Modifiez le code `main.py`** :
   - Ouvrez le fichier `main.py`
   - Allez à la ligne **10** où il est écrit :
     ```python
     MODEL_FILENAME = "votre_modele_dolphin.gguf"
     ```
   - Remplacez `"votre_modele_dolphin.gguf"` par le nom exact de votre fichier. Par exemple : `"dolphin-2.9-llama3-8b.gguf"`.
   
L'application s'occupera toute seule de construire le chemin complet vers ce fichier pour l'utiliser !

---

## 3. Comprendre la structure du code

Le code Python (`main.py`) a été écrit pour être clair et performant. Il contient de nombreux commentaires, mais voici les grands concepts :

* **Interface Flet (UI) :** Flet permet de créer des éléments modernes en Python (Boutons, Textes, Markdown, etc.). Tout le design repose sur un `Row` principal divisé en deux parties (la section visuelle des mâchoires à gauche, le panneau du dossier patient à droite).
* **Le canevas de la Mâchoire (`create_jaw`) :** Puisque la 3D pure est compliquée, on simule l'arcade dentaire avec les mathématiques (`math.cos` et `math.sin`). Les boutons circulaires (les dents en notation FDI, ex: 18 à 28) sont disposés sur un demi-cercle (un `Stack`) pour imiter l'ergonomie d'un logiciel métier 2D.
* **Intéraction et Mémorisation :** Cliquer sur une dent (`tooth_clicked`) mémorise la dent sélectionnée dans la variable `selected_tooth_number` et met à jour le panneau latéral sur lequel le dentiste va venir travailler.
* **Inférence de l'IA asynchrone (`generate_ai_response`) :** Le chargement du Modèle `Llama` est ralenti intentionnellement (il n'est chargé que lorsque vous cliquez sur "Carie" ou "Détartrage" la première fois). Ensuite, la requête à l'IA est envoyée sur un **Thread** parallèle avec la fonction `threading.Thread(...)`. Cela permet de ne pas "figer" la fenêtre de l'application pendant que l'IA écrit sa réponse !

## 4. Lancer l'application

Une fois les dépendances installées et le fichier `.gguf` bien configuré, lancez simplement votre application via Python dans le terminal :

```shell
python main.py
```

Vous obtiendrez immédiatement la belle interface de `Tooth-Vibe` ! Vous pourrez cliquer sur une dent (ex: 46), puis sur une pathologie (ex: Carie) et observer la réponse locale et sécurisée de votre IA.

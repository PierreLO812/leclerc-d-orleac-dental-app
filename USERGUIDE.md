# Guide Utilisateur - Tooth-Vibe (Logiciel Dentaire) 🦷📋

Ce guide vous accompagne pas à pas pour tirer le meilleur parti de votre logiciel **Tooth-Vibe** dans votre pratique quotidienne au cabinet.

---

## 1. Démarrage de l'application
Lancez l'application en utilisant le terminal (`python main.py`). 
L'interface s'ouvre sur l'onglet **"Dossier Clinique & Schéma"** par défaut. 

## 2. Gestion des Patients
### Création d'un dossier
- Cliquez sur l'icône **"Bonhomme avec un plus"** en haut à droite.
- Saisissez le nom complet du patient et cliquez sur **Créer**. le dossier est instantanément sélectionné et sauvegardé pour vos prochaines sessions.

### Sélection d'un patient existant
- Utilisez le menu déroulant en haut à gauche pour changer de patient. Tout l'historique de la dentition se mettra à jour automatiquement.

## 3. Schéma Dentaire Interactif
- La vue de gauche affiche l'arcade dentaire complète.
- **Sélectionner une dent** : Cliquez sur le numéro d'une dent. Elle deviendra **turquoise**, indiquant qu'elle est "en cours d'examen".
- Les dents ayant déjà subi une intervention sont marquées par une **bordure rouge** distinctive pour une identification visuelle rapide.

## 4. Diagnostics & Actes (IA Clinique)
Lorsqu'une dent est sélectionnée :
1. Cliquez sur l'un des boutons d'actes (par exemple: **Lésion carieuse**, **Extraction**, **Couronne**).
2. Le logiciel enregistre l'acte pour cette dent spécifique.
3. L'intelligence artificielle (le modèle GGUF local) analyse la pathologie et génère un **avis clinique** complet en bas de la page.
4. L'historique de la dent s'enrichit de cette nouvelle intervention avec la date et l'heure automatiques.

## 5. Imagerie 3D (Scans STL/OBJ)
Pour consulter ou importer des fichiers 3D (empreintes optiques) :
1. Allez dans l'onglet **"Imagerie (Scans 3D STL)"**.
2. Cliquez sur **Importer une empreinte (STL)**. Sélectionnez votre fichier `.stl` ou `.obj`. 
3. Le fichier est ajouté au dossier du patient actuel.
4. Cliquez sur **l'icône d'ouverture** à droite du scan pour lancer le lecteur 3D externe haute performance. 
   *Note : Vous pouvez manipuler le modèle 3D avec votre souris (rotation, zoom) dans cette fenêtre dédiée.*

## 6. Confidentialité (Privacy)
Tooth-Vibe fonctionne **entièrement hors-ligne**. Aucune donnée patient (nom, historique, scans) n'est envoyée vers des serveurs externes. L'intelligence artificielle tourne localement sur votre processeur ou votre carte graphique, garantissant une protection maximale contre les fuites de données.

---
En cas de bug ou de lenteur lors de la génération de l'IA, assurez-vous que votre fichier GGUF est bien présent dans le dossier `/gguf` et que vous disposez de suffisamment de mémoire vive (RAM).

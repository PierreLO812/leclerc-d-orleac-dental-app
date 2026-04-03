import json
import os
import uuid
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), "patients.json")

class Database:
    """Gestionnaire de persistance pour les dossiers patients (MVC: Modèle)."""
    
    def __init__(self):
        self.data = {"patients": {}}
        self.load()

    def load(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    self.data = json.load(f)
            except Exception as e:
                print("Erreur de récupération DB:", e)

    def save(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4, ensure_ascii=False)

    def get_patients(self):
        return self.data.get("patients", {})

    def get_patient(self, pid):
        return self.data.get("patients", {}).get(pid)

    def add_patient(self, name):
        pid = str(uuid.uuid4())
        self.data["patients"][pid] = {
            "name": name,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "teeth": {}
        }
        self.save()
        return pid, name

    def add_pathology(self, pid, tooth, pathology, ai_advice):
        patient = self.get_patient(pid)
        if not patient: return
        
        t_str = str(tooth)
        if "teeth" not in patient:
            patient["teeth"] = {}
        if t_str not in patient["teeth"]:
            patient["teeth"][t_str] = {"pathologies": [], "history": []}

        if pathology not in patient["teeth"][t_str]["pathologies"]:
            patient["teeth"][t_str]["pathologies"].append(pathology)

        patient["teeth"][t_str]["history"].append({
            "type": pathology,
            "ai_advice": ai_advice,
            "date": datetime.now().strftime("%d/%m/%Y à %H:%M")
        })
        self.save()

    def add_stl_scan(self, pid, name, filepath):
        """Ajoute une empreinte 3D/STL au profil du patient."""
        patient = self.get_patient(pid)
        if not patient: return
        
        if "scans" not in patient:
            patient["scans"] = []
            
        patient["scans"].append({
            "name": name,
            "filepath": filepath,
            "date": datetime.now().strftime("%d/%m/%Y")
        })
        self.save()

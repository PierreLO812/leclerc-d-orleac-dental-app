import os

try:
    from llama_cpp import Llama
    LLAMA_INSTALLED = True
except ImportError:
    LLAMA_INSTALLED = False

# Nom par défaut pour le modèle
MODEL_FILENAME = "Ministral-3-14B-Instruct-2512-Q3_K_M.gguf"
MODEL_PATH = os.path.join(os.path.dirname(__file__), "gguf", MODEL_FILENAME)

class LLMService:
    """Service encapsulant le modèle d'IA pour garder le fichier UI propre."""
    
    def __init__(self):
        self._model = None

    def load(self):
        """Charge le modèle uniquement s'il ne l'est pas déjà."""
        if not LLAMA_INSTALLED:
            return False, "La bibliothèque 'llama-cpp-python' n'est pas installée. \nUtilisez 'pip install llama-cpp-python' (nécessite Build Tools C++ sur Windows)."

        if self._model is not None:
            return True, "Déjà chargé"
            
        if not os.path.exists(MODEL_PATH):
            return False, f"Fichier de modèle introuvable. \nPlacez un fichier .gguf nommé '{MODEL_FILENAME}' dans le dossier 'gguf'."
            
        try:
            self._model = Llama(model_path=MODEL_PATH, n_ctx=2048, verbose=False)
            return True, "Modèle chargé avec succès"
        except Exception as e:
            return False, f"Erreur lors du chargement : {str(e)}"

    def generate_advice(self, pathology, tooth):
        """Gère la création du prompt et l'inférence."""
        if not self._model:
            # Fallback simple pour la démonstration si le modèle n'est pas là
            return f"[MODE DÉMO] Traitement pour {pathology} sur la dent {tooth} : \n1. Examen radiologique préliminaire.\n2. Nettoyage de la zone concernée.\n3. Application du protocole standard pour {pathology}.\n4. Suivi post-opératoire à 1 semaine."

        prompt = f"""<|im_start|>system
Tu es "Tooth-Vibe IA", un assistant clinique expert et professionnel en dentisterie. Tu es concis et clair.<|im_end|>
<|im_start|>user
Le patient a été diagnostiqué de la pathologie suivante : {pathology} sur la dent {tooth}. 
Quelles sont les recommandations étape par étape du traitement clinique et les soins liés ?<|im_end|>
<|im_start|>assistant
"""
        response = self._model(
            prompt, 
            max_tokens=300, 
            stop=["<|im_end|>", "user:"], 
            echo=False, 
            temperature=0.3
        )
        return response['choices'][0]['text'].strip()

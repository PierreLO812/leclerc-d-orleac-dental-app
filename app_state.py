class AppState:
    """Gestionnaire d'état centralisé. Assure la communication entre UI et Logique."""
    
    def __init__(self, db, llm):
        self.db = db
        self.llm = llm
        
        self.patient_id = None
        self.tooth = None
        
        # Références vers les interfaces (pour déclencher leur mise à jour)
        self.jaw_view = None
        self.clinical_panel = None
        self.stl_panel = None
        self.page = None

    def set_views(self, jaw, panel, stl_panel, page):
        self.jaw_view = jaw
        self.clinical_panel = panel
        self.stl_panel = stl_panel
        self.page = page

    def set_patient(self, pid):
        """Change le patient actif et demande la mise à jour visuelle."""
        self.patient_id = pid
        self.tooth = None
        self.trigger_update()

    def set_tooth(self, tooth_num):
        """Sélectionne une dent et met à jour l'état visuel."""
        self.tooth = tooth_num
        self.trigger_update()

    def trigger_update(self):
        """Rafraîchit l'intégralité de l'interface en fonction des données actuelles."""
        if self.jaw_view:
            self.jaw_view.update_view()
        if self.clinical_panel:
            self.clinical_panel.update_view()
        if self.stl_panel:
            self.stl_panel.update_view()
        if self.page:
            self.page.update()

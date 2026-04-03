import flet as ft
import threading

class ClinicalPanel(ft.Container):
    """Composant visuel représentant le dossier clinique et l'IA."""
    
    def __init__(self, state_manager, page: ft.Page):
        super().__init__()
        self.state = state_manager
        self.page = page
        
        self.expand = 3
        self.padding = 20
        self.bgcolor = ft.colors.SURFACE
        self.border_radius = 15
        self.border = ft.border.all(1, ft.colors.WHITE10)
        
        # --- Instanciation des widgets globaux à ce composant ---
        self.patient_dropdown = ft.Dropdown(
            label="Sélectionner un patient",
            options=self._generate_dropdown_options(),
            width=300,
            bgcolor=ft.colors.SURFACE_VARIANT,
            on_change=self._on_patient_change
        )
        
        self.selected_tooth_display = ft.Text("Aucune dent sélectionnée", size=22, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE)
        self.history_display = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)
        self.ai_response_display = ft.Markdown("L'IA est prête à vous assister.", selectable=True, extension_set=ft.MarkdownExtensionSet.GITHUB_WEB)
        self.loading_ring = ft.ProgressRing(visible=False, width=20, height=20)
        
        # --- Assemblage de la vue ---
        self.content = ft.Column(
            controls=[
                # En-tête / Sélecteur Patient
                ft.Row([
                    self.patient_dropdown, 
                    ft.IconButton(icon=ft.icons.PERSON_ADD, on_click=self._new_patient_dialog, tooltip="Nouveau Patient", bgcolor=ft.colors.CYAN_900)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                
                ft.Divider(height=30),
                self.selected_tooth_display,
                ft.Text("Ajouter acte diagnostic :", size=14, color=ft.colors.WHITE70),
                
                # Boutons Actes
                ft.Row(controls=[
                    ft.ElevatedButton("Lésion carieuse", icon=ft.icons.MEDICAL_SERVICES, on_click=self._on_pathology_click, bgcolor=ft.colors.RED_900, color=ft.colors.WHITE),
                    ft.ElevatedButton("Détartrage / Surfaçage", icon=ft.icons.CLEANING_SERVICES, on_click=self._on_pathology_click, bgcolor=ft.colors.BLUE_900, color=ft.colors.WHITE),
                    ft.ElevatedButton("Couronne", icon=ft.icons.SHIELD, on_click=self._on_pathology_click, bgcolor=ft.colors.AMBER_900, color=ft.colors.WHITE),
                    ft.ElevatedButton("Extraction", icon=ft.icons.WARNING, on_click=self._on_pathology_click, bgcolor=ft.colors.BLACK45, color=ft.colors.WHITE),
                ], wrap=True),
                
                ft.Divider(height=30),
                
                # Historique
                ft.Text("Historique de la dent :", size=16, weight="bold"),
                ft.Container(
                    content=self.history_display, height=200, bgcolor="#1A1C1E", 
                    border=ft.border.all(1, ft.colors.WHITE24), border_radius=8, padding=10
                ),
                
                ft.Divider(height=10, color=ft.colors.TRANSPARENT),
                
                # Zone Affichage IA
                ft.Row([
                    ft.Icon(ft.icons.SMART_TOY, color=ft.colors.CYAN_300), 
                    ft.Text("Dernier avis IA :", size=16, weight="bold"), 
                    self.loading_ring
                ]),
                ft.Container(
                    content=ft.Column([self.ai_response_display], scroll=ft.ScrollMode.AUTO), 
                    expand=True, bgcolor="#1A1C1E", padding=10, border_radius=8, 
                    border=ft.border.all(1, ft.colors.WHITE10)
                )
            ]
        )

    def _generate_dropdown_options(self):
        return [ft.dropdown.Option(pid, p["name"]) for pid, p in self.state.db.get_patients().items()]

    def _on_patient_change(self, e):
        self.state.set_patient(self.patient_dropdown.value)

    def _new_patient_dialog(self, e):
        """Ouvre un popup pour créer un compte patient."""
        def add_p(ev):
            name = name_input.value.strip()
            if name:
                pid, _ = self.state.db.add_patient(name)
                # Ajoute à la vue sans tout recharger
                self.patient_dropdown.options.append(ft.dropdown.Option(pid, name))
                self.patient_dropdown.value = pid
                self.state.set_patient(pid)
            self.page.close(dlg)

        name_input = ft.TextField(label="Nom et Prénom du patient", autofocus=True)
        dlg = ft.AlertDialog(
            title=ft.Text("Créer un dossier clinique"),
            content=name_input,
            actions=[
                ft.TextButton("Annuler", on_click=lambda _: self.page.close(dlg)), 
                ft.ElevatedButton("Créer", on_click=add_p, bgcolor=ft.colors.CYAN_700, color=ft.colors.WHITE)
            ]
        )
        self.page.open(dlg)

    def _on_pathology_click(self, e):
        """Déclenché lors du clic sur Carie ou Détartrage."""
        if not self.state.patient_id:
            self.ai_response_display.value = "⚠️ **Sélectionnez d'abord un patient courant.**"
            self.page.update()
            return
        if not self.state.tooth:
            self.ai_response_display.value = "⚠️ **Sélectionnez d'abord une dent.**"
            self.page.update()
            return
            
        pathology = e.control.text
        
        # Loader
        self.loading_ring.visible = True
        self.ai_response_display.value = f"***L'IA réfléchit...***\nEnregistrement en cours de '{pathology}' sur la dent {self.state.tooth}..."
        self.page.update()
        
        # On utilise un Thread pour ne pas faire geler la fenêtre (Freeze)
        threading.Thread(
            target=self._run_ai, 
            args=(pathology, self.state.tooth, self.state.patient_id), 
            daemon=True
        ).start()

    def _run_ai(self, pathology, tooth, patient_id):
        """Exécution purement backend de l'IA (lancée sur son Thread)."""
        # S'assure que l'IA est chargée
        success, msg = self.state.llm.load()
        
        # On ne bloque pas si l'IA échoue (permet de tester l'UI instantanément)
        error_prefix = ""
        if not success:
            error_prefix = f"⚠️ **Note:** {msg}\n\n"
            
        try:
            # Génère la réponse LLM (ou le mock si success est False)
            ai_advice = self.state.llm.generate_advice(pathology, tooth)
            full_response = error_prefix + ai_advice
            
            # Sauvegarde immédiatement (Pathologie + Avis IA) en DB (JSON)
            self.state.db.add_pathology(patient_id, tooth, pathology, ai_advice)
            # Prépare l'affichage de la réponse textuelle
            self.ai_response_display.value = full_response
            
            # Demande à tout le logiciel (Modèle MVC) de refléter cette nouveauté (ex: changer rouge en DB)
            self.state.trigger_update()
            
        except Exception as e:
            self.ai_response_display.value = f"**Erreur IA Backend:** {str(e)}"
        finally:
            self.loading_ring.visible = False
            self.page.update()

    def update_view(self):
        """Méthode appelée par le State Manager pour synchroniser la Vue."""
        # 1. Met à jour le texte visuel de la dent
        if self.state.tooth:
            self.selected_tooth_display.value = f"Dent examinée : {self.state.tooth}"
            self.selected_tooth_display.color = ft.colors.CYAN_200
        else:
            self.selected_tooth_display.value = "Aucune dent sélectionnée"
            self.selected_tooth_display.color = ft.colors.WHITE
            
        # 2. Lit et recompose l'historique de cette dent
        self.history_display.controls.clear()
        patient = self.state.db.get_patient(self.state.patient_id)
        
        if not patient:
            self.history_display.controls.append(ft.Text("Veuillez sélectionner un profil patient.", color=ft.colors.WHITE54))
            return
            
        if not self.state.tooth:
            self.history_display.controls.append(ft.Text("Veuillez sélectionner une dent sur la gauche.", color=ft.colors.WHITE54))
            return
            
        events = patient.get("teeth", {}).get(str(self.state.tooth), {}).get("history", [])
        if not events:
            self.history_display.controls.append(ft.Text("Aucune intervention passée.", italic=True, color=ft.colors.WHITE54))
            return
            
        for ev in reversed(events):
            self.history_display.controls.append(
                ft.Container(
                    margin=ft.margin.only(bottom=10), padding=10, 
                    bgcolor=ft.colors.SURFACE_VARIANT, border_radius=8,
                    content=ft.Column([
                        ft.Text(f"📅 {ev['date']} - {ev['type']}", weight="bold", color=ft.colors.CYAN_200),
                        ft.Text("Avis de l'IA le jour du soin :", size=11, color=ft.colors.WHITE70),
                        ft.Text(ev['ai_advice'], size=13)
                    ], spacing=2)
                )
            )

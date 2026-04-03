import flet as ft
import threading

class STLPanel(ft.Container):
    """Lecteur et gestionnaire de fichiers 3D (STL) du patient courant."""
    
    def __init__(self, state_manager, page: ft.Page):
        super().__init__()
        self.state = state_manager
        self.page = page
        
        self.expand = True
        self.padding = 20
        self.bgcolor = ft.colors.SURFACE
        self.border_radius = 15
        
        self.scans_list = ft.ListView(expand=True, spacing=10)
        
        # Outil de sélection de fichiers
        self.file_picker = ft.FilePicker(on_result=self._on_file_picked)
        self.page.overlay.append(self.file_picker)
        
        self.content = ft.Column(
            controls=[
                ft.Text("Imagerie Numérique 3D (Scans STL/OBJ)", size=26, weight=ft.FontWeight.BOLD, color=ft.colors.TEAL_300),
                ft.Text("Conservez les empreintes optiques et lancez-les dans le lecteur 3D externe hautement optimisé.", color=ft.colors.WHITE70),
                ft.Divider(height=20, color=ft.colors.WHITE24),
                
                ft.Row([
                    ft.ElevatedButton(
                        "Importer une empreinte (STL)", 
                        icon=ft.icons.UPLOAD_FILE, 
                        on_click=lambda _: self.file_picker.pick_files(allowed_extensions=["stl", "obj"]), 
                        bgcolor=ft.colors.TEAL_700, 
                        color=ft.colors.WHITE
                    )
                ]),
                
                ft.Divider(height=20, color=ft.colors.TRANSPARENT),
                ft.Text("Modèles enregistrés pour ce patient :", size=18, weight="bold"),
                ft.Container(
                    content=self.scans_list,
                    expand=True,
                    padding=10,
                    bgcolor="#1A1C1E",
                    border=ft.border.all(1, ft.colors.WHITE10),
                    border_radius=8
                )
            ]
        )
        
    def _on_file_picked(self, e: ft.FilePickerResultEvent):
        if not e.files:
            return
        if not self.state.patient_id:
            # On pourrait afficher une Snackbar ici
            self.page.snack_bar = ft.SnackBar(ft.Text("Veuillez d'abord sélectionner un patient dans le Dossier Clinique."), bgcolor=ft.colors.RED_900)
            self.page.snack_bar.open = True
            self.page.update()
            return
            
        filepath = e.files[0].path
        filename = e.files[0].name
        
        self.state.db.add_stl_scan(self.state.patient_id, filename, filepath)
        self.update_view()
        self.page.update()
        
    def _open_stl(self, filepath):
        """Lance Trimesh dans une fenêtre indépendante dédiée."""
        self.page.snack_bar = ft.SnackBar(ft.Text(f"Ouverture du fichier 3D : {filepath}..."), bgcolor=ft.colors.TEAL_700)
        self.page.snack_bar.open = True
        self.page.update()
        
        def show():
            try:
                import trimesh
                mesh = trimesh.load(filepath)
                # Ouvre une superbe fenêtre 3D accélérée matériellement
                mesh.show(viewer='gl') 
            except Exception as ex:
                print(f"Erreur d'ouverture STL : {ex}")
                
        # Le thread permet à Flet de ne pas s'arrêter
        threading.Thread(target=show, daemon=True).start()
        
    def update_view(self):
        """Mise à jour de la liste selon le patient sélectionné."""
        self.scans_list.controls.clear()
        patient = self.state.db.get_patient(self.state.patient_id)
        
        if not patient:
            self.scans_list.controls.append(ft.Text("Veuillez sélectionner ou créer un profil patient dans l'onglet 'Dossier Clinique'.", italic=True, color=ft.colors.WHITE54))
            return
            
        scans = patient.get("scans", [])
        if not scans:
            self.scans_list.controls.append(ft.Text("Aucun scan associé à ce patient actuellement.", italic=True, color=ft.colors.WHITE54))
            return
            
        for scan in scans:
            self.scans_list.controls.append(
                ft.ListTile(
                    leading=ft.Icon(ft.icons.VIEW_IN_AR, color=ft.colors.TEAL_300, size=30),
                    title=ft.Text(f"{scan['name']}", weight="bold"),
                    subtitle=ft.Text(f"Importé le {scan.get('date', 'N/A')}\n{scan['filepath']}", size=12),
                    trailing=ft.IconButton(
                        icon=ft.icons.OPEN_IN_NEW, 
                        tooltip="Ouvrir le lecteur 3D matériel", 
                        icon_color=ft.colors.CYAN_300,
                        on_click=lambda e, fp=scan['filepath']: self._open_stl(fp)
                    )
                )
            )

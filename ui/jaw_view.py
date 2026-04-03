import flet as ft
import math

class JawView(ft.Container):
    """Composant visuel de la Mâchoire et gestion de ses interactivités."""
    
    def __init__(self, state_manager):
        super().__init__()
        self.state = state_manager
        
        # Dictionnaire pour référencer et manipuler les boutons dentaires
        self.teeth_buttons = {}
        
        self.expand = 4
        self.padding = 10
        self.content = ft.Column(
            controls=[
                ft.Text("Schéma Dentaire Interactif", size=24, weight=ft.FontWeight.W_500),
                ft.Text("Vue odontologique : Rouge=Carie, Bleu=Détartrage, Orange=Couronne, Noir=Extraction", size=12, color=ft.colors.WHITE54, italic=True),
                ft.Divider(color=ft.colors.TRANSPARENT),
                ft.Text("Arcade Supérieure", size=16),
                self._build_jaw(is_upper=True),
                ft.Divider(height=20, color=ft.colors.WHITE24),
                ft.Text("Arcade Inférieure", size=16),
                self._build_jaw(is_upper=False)
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def _build_jaw(self, is_upper=True):
        """Logique de génération d'arc en Flex/Stack."""
        teeth_numbers = [18, 17, 16, 15, 14, 13, 12, 11, 21, 22, 23, 24, 25, 26, 27, 28] if is_upper else [48, 47, 46, 45, 44, 43, 42, 41, 31, 32, 33, 34, 35, 36, 37, 38]
        jaw_stack = ft.Stack(width=600, height=250)
        center_x = 300
        radius_x = 260
        radius_y = 100
        
        for i, tooth_num in enumerate(teeth_numbers):
            angle = math.pi - (i / 15) * math.pi
            x = center_x + radius_x * math.cos(angle)
            y = 180 - radius_y * math.sin(angle) if is_upper else 50 + radius_y * math.sin(angle)
                
            btn = ft.ElevatedButton(
                text=str(tooth_num),
                data=tooth_num,
                on_click=self._on_tooth_click,
                style=ft.ButtonStyle(
                    shape=ft.CircleBorder(),
                    padding=10,
                    bgcolor=ft.colors.SURFACE_VARIANT,
                    color=ft.colors.ON_SURFACE
                ),
                width=45,
                height=45
            )
            self.teeth_buttons[tooth_num] = btn
            jaw_stack.controls.append(ft.Container(content=btn, left=x - 22.5, top=y - 22.5))
            
        return jaw_stack

    def _on_tooth_click(self, e):
        """Action au clic."""
        self.state.set_tooth(e.control.data)

    def update_view(self):
        """Méthode appelée par le State Manager pour rafraîchir les couleurs."""
        patient = self.state.db.get_patient(self.state.patient_id)
        
        for tn, btn in self.teeth_buttons.items():
            # Reset par défaut
            btn.style.bgcolor = ft.colors.SURFACE_VARIANT
            btn.style.color = ft.colors.ON_SURFACE
            
            # Application de l'état clinique (couleurs de dentisterie)
            if patient:
                td = patient.get("teeth", {}).get(str(tn), {})
                pathologies = td.get("pathologies", [])
                
                # Ordre de priorité visuelle
                if "Extraction" in pathologies:
                    btn.style.bgcolor = ft.colors.BLACK45
                    btn.style.color = ft.colors.WHITE54
                elif "Couronne" in pathologies:
                    btn.style.bgcolor = ft.colors.AMBER_900
                    btn.style.color = ft.colors.WHITE
                elif "Lésion carieuse" in pathologies and "Détartrage / Surfaçage" in pathologies:
                    btn.style.bgcolor = ft.colors.PURPLE_900
                    btn.style.color = ft.colors.WHITE
                elif "Lésion carieuse" in pathologies:
                    btn.style.bgcolor = ft.colors.RED_900
                    btn.style.color = ft.colors.WHITE
                elif "Détartrage / Surfaçage" in pathologies:
                    btn.style.bgcolor = ft.colors.BLUE_900
                    btn.style.color = ft.colors.WHITE
                    
            # Subrillance en cas de sélection
            if self.state.tooth == tn:
                btn.style.side = ft.BorderSide(3, ft.colors.CYAN_300)
            else:
                btn.style.side = ft.BorderSide(1, ft.colors.TRANSPARENT)

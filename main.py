import flet as ft
from database import Database
from llm_service import LLMService
from app_state import AppState
from ui.jaw_view import JawView
from ui.clinical_panel import ClinicalPanel
from ui.stl_panel import STLPanel

def main(page: ft.Page):
    # --- Configurations Générales du logiciel ---
    page.title = "Tooth-Vibe - Logiciel Dentaire Professionnel"
    page.padding = 0
    
    # Très beau thème de base : Teintes Turquoise/Cyan (très apprécié en médical)
    page.theme = ft.Theme(
        color_scheme_seed=ft.colors.TEAL,
        font_family="Roboto",
    )
    page.theme_mode = ft.ThemeMode.DARK 
    page.window_width = 1350
    page.window_height = 850

    # --- Initialisation de la Couche de Données (Backend) ---
    # Cette approche MVC/MVVM garantit un logiciel rapide et évolutif !
    db = Database()
    llm = LLMService()
    
    # State Manager (Chef d'orchestre)
    state = AppState(db, llm)

    # --- Initialisation de la Couche Visuelle (Frontend) ---
    jaw_view = JawView(state)
    clinical_panel = ClinicalPanel(state, page)
    stl_panel = STLPanel(state, page)
    
    # On connecte l'interface au State Manager
    state.set_views(jaw_view, clinical_panel, stl_panel, page)

    # --- Conception de la fenêtre principale avec Onglets ---
    
    # Premier onglet : L'espace clinique classique avec le schéma
    clinical_tab_content = ft.Container(
        padding=20,
        content=ft.Row(
            controls=[
                jaw_view,
                ft.VerticalDivider(width=1, color=ft.colors.WHITE10),
                clinical_panel
            ],
            expand=True
        )
    )
    
    tabs = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        tabs=[
            ft.Tab(
                text="Dossier Clinique & Schéma", 
                icon=ft.icons.MEDICAL_INFORMATION, 
                content=clinical_tab_content
            ),
            ft.Tab(
                text="Imagerie (Scans 3D STL)", 
                icon=ft.icons.VIEW_IN_AR, 
                content=stl_panel
            )
        ],
        expand=True
    )

    # Un bel arrière plan gradient clinique
    page.add(
        ft.Container(
            expand=True,
            gradient=ft.LinearGradient(
                begin=ft.alignment.top_left,
                end=ft.alignment.bottom_right,
                colors=["#09111e", "#0d1f2b"] # Dégradé bleu/cyan très sombre
            ),
            content=tabs
        )
    )

if __name__ == "__main__":
    ft.app(target=main)

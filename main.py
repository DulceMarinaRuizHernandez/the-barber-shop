import flet as ft
from login_view import LoginView
from register_view import RegistroView
from menu_view import MenuView
from agendar_cita_view import AgendarCitaView
from perfil_view import PerfilView
from citas_expandidas_view import CitasExpandidasView
from modificar_cita_view import ModificarCitaView
from lista_servicios_view import ListaServiciosView


def main(page: ft.Page):

    page.title = "The Barber Shop"
    page.padding = 0
    page.margin = 0
    page.bgcolor = "black"

    page.window.width = 400
    page.window.height = 750

    # Fondo con imagen
    def fondo_con_contenido(vista):
        return ft.Stack(
            expand=True,
            controls=[
                ft.Image(
                    src="fondo.jpg",
                    fit=ft.BoxFit.COVER,
                    expand=True,
                    width=2000,
                    height=2000
                ),
                # Overlay oscuro semitransparente - menos invasivo
                ft.Container(
                    expand=True,
                    bgcolor="#88000000"
                ),
                ft.Container(
                    content=vista,
                    alignment=ft.Alignment(0, 0),
                    expand=True,
                    bgcolor="transparent"
                )
            ]
        )

    # Navegación entre pantallas
    def navegar(ruta):

        page.controls.clear()

        # LOGIN
        if ruta == "/":
            page.add(
                fondo_con_contenido(
                    LoginView(navegar)
                )
            )

        # REGISTRO
        elif ruta == "/registro":
            page.add(
                fondo_con_contenido(
                    RegistroView(navegar)
                )
            )

        # MENÚ PRINCIPAL
        elif ruta == "/menu":
            page.add(
                fondo_con_contenido(
                    MenuView(navegar)
                )
            )

        # AGENDAR CITA
        elif ruta.startswith("/agendar"):
            # Extraer el servicio de la URL (ej: /agendar?servicio=Corte%20de%20cabello)
            servicio = None
            if "?servicio=" in ruta:
                servicio = ruta.split("?servicio=")[1].replace("%20", " ")
            
            page.add(
                fondo_con_contenido(
                    AgendarCitaView(page, navegar, servicio)
                )
            )

        elif ruta == "/perfil":
            page.add(
                fondo_con_contenido(
                    PerfilView(navegar)
                )
            )

        # CITAS EXPANDIDAS
        elif ruta == "/citas_expandidas":
            page.add(
                fondo_con_contenido(
                    CitasExpandidasView(navegar)
                )
            )

        # MODIFICAR CITA
        elif ruta.startswith("/modificar_cita"):
            # Extraer el ID de la cita de la URL (ej: /modificar_cita?id=20260601143025)
            cita_id = None
            if "?id=" in ruta:
                cita_id = ruta.split("?id=")[1]
            
            if cita_id:
                page.add(
                    fondo_con_contenido(
                        ModificarCitaView(page, navegar, cita_id)
                    )
                )

        # LISTA DE SERVICIOS
        elif ruta == "/servicios":
            page.add(
                fondo_con_contenido(
                    ListaServiciosView(navegar)
                )
            )

        page.update()

        

    # Pantalla inicial
    navegar("/")


if __name__ == "__main__":
    ft.app(
        target=main,
        assets_dir="assets"
    )
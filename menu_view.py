import flet as ft
from citas_manager import cargar_citas, cancelar_cita, hay_citas


def MenuView(navegar):

    citas_guardadas = cargar_citas()
    estado_expandido = {"value": False}

    def actualizar_citas():
        nonlocal citas_guardadas
        citas_guardadas = cargar_citas()

    def mostrar_lista_expandida():
        navegar("/citas_expandidas")

    def tarjeta_servicio(icono, texto, ruta=None):
        icono_obj = ft.Icon(icono, size=45, color="#D4AF37")
        texto_obj = ft.Text(
            texto,
            color="white",
            size=15,
            weight=ft.FontWeight.BOLD,
            text_align=ft.TextAlign.CENTER
        )

        container = ft.Container(
            width=150,
            height=150,
            border_radius=20,
            bgcolor="#1E1E1E",
            border=ft.Border.all(2, "#D4AF37"),
            on_click=lambda _: navegar(ruta) if ruta else None,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10,
                controls=[icono_obj, texto_obj]
            )
        )

        def on_hover(e):
            if e.data == "true":
                container.bgcolor = "#D4AF37"
                icono_obj.color = "black"
                texto_obj.color = "black"
            else:
                container.bgcolor = "#1E1E1E"
                icono_obj.color = "#D4AF37"
                texto_obj.color = "white"
            container.update()

        container.on_hover = on_hover
        return container

    return ft.Container(
        expand=True,
        padding=20,
        bgcolor="transparent",
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=25,
            controls=[

                ft.Column(
                    spacing=12,
                    controls=[
                        ft.Text(
                            "The Barber Shop",
                            color="#D4AF37",
                            size=32,
                            weight=ft.FontWeight.W_900
                        ),
                        ft.Text(
                            "Hola, Juan",
                            color="white",
                            size=16,
                            weight=ft.FontWeight.BOLD
                        ),
                        ft.Container(
                            width=50,
                            height=2,
                            bgcolor="#D4AF37",
                            border_radius=1
                        )
                    ]
                ),

                ft.Column(
                    spacing=15,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=15,
                            controls=[
                                tarjeta_servicio(
                                    ft.Icons.CONTENT_CUT,
                                    "Reservar servicio",
                                    "/servicios"
                                )
                            ]
                        ),

                        ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=15,
                            controls=[
                                tarjeta_servicio(
                                    ft.Icons.PERSON,
                                    "Perfil",
                                    "/perfil"
                                ),
                                tarjeta_servicio(
                                    ft.Icons.SETTINGS,
                                    "Configuración"
                                )
                            ]
                        )
                    ]
                ),

                ft.Container(
                    padding=20,
                    border_radius=20,
                    bgcolor="rgba(30, 30, 30, 0.8)",
                    border=ft.Border.all(2, "#D4AF37"),
                    content=ft.Column(
                        spacing=12,
                        scroll=ft.ScrollMode.AUTO,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        "Mis citas agendadas",
                                        color="#D4AF37",
                                        size=14,
                                        weight=ft.FontWeight.BOLD
                                    ),
                                    ft.Text(
                                        f"({len(cargar_citas())})" if hay_citas() else "",
                                        color="white",
                                        size=13
                                    )
                                ]
                            ),

                            ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=15,
                                controls=[
                                    ft.Icon(
                                        ft.Icons.CALENDAR_MONTH,
                                        size=50,
                                        color="#D4AF37"
                                    ),
                                    ft.Text(
                                        "No tienes citas agendadas",
                                        color="white",
                                        size=16,
                                        weight=ft.FontWeight.BOLD,
                                        text_align=ft.TextAlign.CENTER
                                    ),
                                    ft.Text(
                                        "Comienza a reservar desde Servicios",
                                        color="white70",
                                        size=12,
                                        text_align=ft.TextAlign.CENTER
                                    ),
                                    ft.FilledButton(
                                        "Reservar servicio",
                                        icon=ft.Icons.CONTENT_CUT,
                                        width=200,
                                        on_click=lambda _: navegar("/servicios"),
                                        style=ft.ButtonStyle(
                                            color="black",
                                            bgcolor="#D4AF37"
                                        )
                                    )
                                ]
                            ) if not hay_citas() else ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Container(
                                        padding=12,
                                        border_radius=10,
                                        bgcolor="#1E1E1E",
                                        border=ft.Border.all(1, "#D4AF37"),
                                        content=ft.Column(
                                            spacing=8,
                                            controls=[
                                                ft.Text(
                                                    cargar_citas()[0]["fecha"],
                                                    color="#D4AF37",
                                                    size=14,
                                                    weight=ft.FontWeight.BOLD
                                                ),
                                                ft.Text(
                                                    f"⭐ {cargar_citas()[0]['servicio']}",
                                                    color="#D4AF37",
                                                    size=11,
                                                    weight=ft.FontWeight.BOLD
                                                ),
                                                ft.Text(
                                                    f"⏰ {cargar_citas()[0]['hora']} • {cargar_citas()[0]['barbero']}",
                                                    color="white",
                                                    size=12
                                                )
                                            ]
                                        )
                                    ),

                                    ft.FilledButton(
                                        f"Ver mis {len(cargar_citas())} cita{'s' if len(cargar_citas()) > 1 else ''}",
                                        icon=ft.Icons.EXPAND_MORE,
                                        width=250,
                                        on_click=lambda _: mostrar_lista_expandida(),
                                        style=ft.ButtonStyle(
                                            color="black",
                                            bgcolor="#D4AF37"
                                        )
                                    )
                                ]
                            )
                        ]
                    )
                ),

                ft.Container(
                    padding=16,
                    border_radius=16,
                    bgcolor="rgba(0, 0, 0, 0.3)",
                    border=ft.Border.all(1.5, "#D4AF37"),
                    content=ft.Column(
                        spacing=8,
                        controls=[
                            ft.Text(
                                "🔥 Promoción de la semana",
                                color="#D4AF37",
                                size=13,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                "Corte + Barba",
                                color="white",
                                size=15,
                                weight=ft.FontWeight.W_900
                            ),
                            ft.Text(
                                "20% OFF",
                                color="#D4AF37",
                                size=14,
                                weight=ft.FontWeight.BOLD
                            )
                        ]
                    )
                )
            ]
        )
    )
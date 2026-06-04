import flet as ft

def ListaServiciosView(navegar):

    servicios = [
        {
            "id": 1,
            "nombre": "Corte de cabello",
            "descripcion": "Nuestros barberos expertos en cortes modernos y clásicos. Adaptamos el estilo a tu tipo de cabello y personalidad.",
            "precio": "$250",
            "duracion": "30 min",
            "icono": ft.Icons.CONTENT_CUT,
            "beneficios": ["Cortes personalizados", "Productos premium", "Barberos certificados"]
        },
        {
            "id": 2,
            "nombre": "Barba",
            "descripcion": "Diseño y cuidado profesional de la barba.",
            "precio": "$150",
            "duracion": "20 min",
            "icono": ft.Icons.FACE,
            "beneficios": ["Diseño de barba", "Afeitado de precisión", "Productos premium"]
        },
        {
            "id": 3,
            "nombre": "Corte + Barba",
            "descripcion": "Servicio completo de cabello y barba.",
            "precio": "$350",
            "duracion": "45 min",
            "icono": ft.Icons.STAR,
            "beneficios": ["Servicio premium", "Resultado profesional", "Atención completa"]
        },
        {
            "id": 4,
            "nombre": "Tinte",
            "descripcion": "Coloración profesional con tintes premium.",
            "precio": "$400",
            "duracion": "60 min",
            "icono": ft.Icons.BRUSH,
            "beneficios": ["Cobertura de canas", "Cambio de look", "Productos profesionales"]
        },
        {
            "id": 5,
            "nombre": "Tratamiento capilar",
            "descripcion": "Tratamiento hidratante y regenerador.",
            "precio": "$300",
            "duracion": "40 min",
            "icono": ft.Icons.SPA,
            "beneficios": ["Hidratación profunda", "Cabello saludable", "Regeneración"]
        },
        {
            "id": 6,
            "nombre": "Afeitado clásico",
            "descripcion": "Afeitado tradicional con navaja.",
            "precio": "$200",
            "duracion": "25 min",
            "icono": ft.Icons.SHIELD,
            "beneficios": ["Navaja profesional", "After shave premium", "Experiencia clásica"]
        }
    ]

    servicio_expandido = {"value": None}

    contenedor_principal = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=15,
        scroll=ft.ScrollMode.AUTO
    )

    def actualizar_contenedor():
        contenedor_principal.controls.clear()
        contenedor_principal.controls.append(crear_vista_principal())

    def crear_tarjeta_colapsada(servicio):

        def expandir(_):
            servicio_expandido["value"] = servicio["id"]
            actualizar_contenedor()
            if contenedor_principal.page:
                contenedor_principal.update()

        return ft.Container(
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Row(
                        spacing=15,
                        controls=[
                            ft.Icon(servicio["icono"], color="#D4AF37", size=40),
                            ft.Column(
                                spacing=3,
                                controls=[
                                    ft.Text(servicio["nombre"], color="white", size=16, weight=ft.FontWeight.BOLD),
                                    ft.Text(f"{servicio['precio']} • {servicio['duracion']}", color="#D4AF37", size=12)
                                ]
                            )
                        ]
                    ),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT, color="#D4AF37")
                ]
            ),
            padding=15,
            border_radius=15,
            bgcolor="#1A1A1A",
            border=ft.Border.all(1, "#D4AF37"),
            on_click=expandir,
            ink=True
        )

    def crear_tarjeta_expandida(servicio):

        def colapsar(_):
            servicio_expandido["value"] = None
            actualizar_contenedor()
            if contenedor_principal.page:
                contenedor_principal.update()

        def agendar(_):
            servicio_encoded = servicio["nombre"].replace(" ", "%20")
            navegar(f"/agendar?servicio={servicio_encoded}")

        beneficios = [
            ft.Row(
                spacing=10,
                controls=[
                    ft.Icon(ft.Icons.CHECK_CIRCLE, color="#D4AF37", size=16),
                    ft.Text(beneficio, color="white", size=12)
                ]
            )
            for beneficio in servicio["beneficios"]
        ]

        return ft.Container(
            width=320,
            padding=20,
            border_radius=15,
            bgcolor="#1A1A1A",
            border=ft.Border.all(2, "#D4AF37"),
            content=ft.Column(
                spacing=15,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Row(
                                spacing=15,
                                controls=[
                                    ft.Icon(servicio["icono"], color="#D4AF37", size=45),
                                    ft.Column(
                                        spacing=3,
                                        controls=[
                                            ft.Text(servicio["nombre"], color="white", size=18, weight=ft.FontWeight.BOLD),
                                            ft.Text(f"{servicio['precio']} • {servicio['duracion']}", color="#D4AF37", size=13)
                                        ]
                                    )
                                ]
                            ),
                            ft.IconButton(
                                icon=ft.Icons.CLOSE,
                                icon_color="#D4AF37",
                                on_click=colapsar
                            )
                        ]
                    ),

                    ft.Divider(color="#333333"),

                    ft.Text("Descripción", color="#D4AF37", size=13, weight=ft.FontWeight.BOLD),
                    ft.Text(servicio["descripcion"], color="#CCCCCC", size=12),

                    ft.Divider(color="#333333"),

                    ft.Text("Beneficios", color="#D4AF37", size=13, weight=ft.FontWeight.BOLD),
                    ft.Column(spacing=5, controls=beneficios),

                    ft.Divider(color="#333333"),

                    ft.FilledButton(
                        "AGENDAR ESTE SERVICIO",
                        width=280,
                        height=45,
                        on_click=agendar,
                        style=ft.ButtonStyle(
                            color="black",
                            bgcolor="#D4AF37"
                        )
                    )
                ]
            )
        )

    def crear_vista_principal():

        tarjetas = []

        for servicio in servicios:
            if servicio_expandido["value"] == servicio["id"]:
                tarjetas.append(crear_tarjeta_expandida(servicio))
            else:
                tarjetas.append(crear_tarjeta_colapsada(servicio))

        return ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
            scroll=ft.ScrollMode.AUTO,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.START,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.ARROW_BACK,
                            icon_color="#D4AF37",
                            icon_size=30,
                            tooltip="Volver al menú",
                            on_click=lambda _: navegar("/menu")
                        )
                    ]
                ),

                ft.Icon(ft.Icons.MISCELLANEOUS_SERVICES, color="#D4AF37", size=50),

                ft.Text(
                    "Nuestros servicios",
                    color="#D4AF37",
                    size=22,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Text(
                    "Toca un servicio para ver detalles",
                    color="#888888",
                    size=12
                ),

                ft.Divider(height=15, color="transparent"),

                *tarjetas,

                ft.Divider(height=20, color="transparent"),

                ft.TextButton(
                    "← Volver al menú",
                    on_click=lambda _: navegar("/menu"),
                    style=ft.ButtonStyle(color="#D4AF37")
                )
            ]
        )

    actualizar_contenedor()

    return ft.Container(
        expand=True,
        padding=20,
        bgcolor="transparent",
        content=contenedor_principal
    )
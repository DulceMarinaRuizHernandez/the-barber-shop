import flet as ft
from datetime import datetime, timedelta
from citas_manager import guardar_cita, obtener_horarios_disponibles


def AgendarCitaView(page, navegar, servicio=None):

    # =========================
    # VARIABLES
    # =========================
    fecha_seleccionada = {"value": None}
    hora_seleccionada = {"value": None}
    barbero_seleccionado = {"value": None}

    # =========================
    # BARBEROS
    # =========================
    barberos = [
        {
            "nombre": "Carlos Méndez",
            "especialidad": "Cortes modernos",
            "foto": "👨‍🦱"
        },
        {
            "nombre": "Miguel Ángel",
            "especialidad": "Barba y afeitado",
            "foto": "👨‍🦰"
        },
        {
            "nombre": "Roberto Silva",
            "especialidad": "Tintes y color",
            "foto": "👨‍🦲"
        }
    ]

    # =========================
    # HORARIOS
    # =========================
    horarios = [
        "09:00", "10:00", "11:00",
        "12:00", "13:00", "14:00",
        "15:00", "16:00", "17:00",
        "18:00", "19:00"
    ]

    horarios_no_disponibles = [
        "10:00",
        "11:00",
        "14:00",
        "15:00"
    ]

    # =========================
    # CONTENEDOR PRINCIPAL
    # =========================
    contenedor_principal = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0,
        scroll=ft.ScrollMode.AUTO
    )

    # =========================
    # DATE PICKER
    # =========================
    def fecha_seleccionada_evento(e):

        if e.control.value:
            fecha_seleccionada["value"] = e.control.value
            mostrar_paso2()

    date_picker = ft.DatePicker(
        first_date=datetime.now(),
        last_date=datetime.now() + timedelta(days=30),
        on_change=fecha_seleccionada_evento
    )

    def abrir_calendario(_):

        if date_picker not in page.overlay:
            page.overlay.append(date_picker)

        date_picker.open = True
        page.update()

    # =========================
    # PASO 1 - FECHA
    # =========================
    def mostrar_paso1():

        paso1 = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,

            controls=[

                ft.Icon(
                    ft.Icons.CALENDAR_MONTH,
                    color="#D4AF37",
                    size=50
                ),

                ft.Text(
                    "Selecciona la fecha",
                    color="#D4AF37",
                    size=22,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Divider(height=15, color="transparent"),

                ft.FilledButton(
                    "Abrir calendario",
                    width=250,
                    height=50,
                    on_click=abrir_calendario,
                    style=ft.ButtonStyle(
                        color="black",
                        bgcolor="#D4AF37"
                    )
                ),

                ft.Divider(height=15, color="transparent"),

                ft.TextButton(
                    "← Volver al menú",
                    on_click=lambda _: navegar("/menu"),
                    style=ft.ButtonStyle(
                        color="#D4AF37"
                    )
                )
            ]
        )

        contenedor_principal.controls.clear()
        contenedor_principal.controls.append(paso1)

    # =========================
    # TARJETA BARBERO
    # =========================
    def crear_tarjeta_barbero(barbero, recomendado=False):

        def seleccionar(_):

            barbero_seleccionado["value"] = barbero
            mostrar_paso3()

        return ft.Container(
            width=280,
            padding=15,
            border_radius=15,
            bgcolor="#2A2415" if recomendado else "#1A1A1A",
            border=ft.Border.all(
                2 if recomendado else 1,
                "#D4AF37"
            ),
            on_click=seleccionar,
            ink=True,

            content=ft.Row(
                spacing=15,

                controls=[

                    ft.Text(
                        barbero["foto"],
                        size=50
                    ),

                    ft.Column(
                        spacing=3,

                        controls=[

                            ft.Text(
                                barbero["nombre"],
                                color="white",
                                size=16,
                                weight=ft.FontWeight.BOLD
                            ),

                            ft.Text(
                                barbero["especialidad"],
                                color="#888888",
                                size=12
                            ),

                            ft.Text(
                                "⭐ Recomendado",
                                color="#D4AF37",
                                size=11,
                                weight=ft.FontWeight.BOLD
                            ) if recomendado else ft.Container(height=0)
                        ]
                    )
                ]
            )
        )

    # =========================
    # PASO 2 - BARBERO
    # =========================
    def mostrar_paso2():

        fecha = fecha_seleccionada["value"]

        fecha_texto = (
            f"{fecha.day:02d}/"
            f"{fecha.month:02d}/"
            f"{fecha.year}"
        )

        tarjetas = []

        for i, barbero in enumerate(barberos):

            tarjetas.append(
                crear_tarjeta_barbero(
                    barbero,
                    recomendado=True if i == 0 else False
                )
            )

        paso2 = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
            scroll=ft.ScrollMode.AUTO,

            controls=[

                ft.Icon(
                    ft.Icons.PERSON,
                    color="#D4AF37",
                    size=50
                ),

                ft.Text(
                    "Selecciona tu barbero",
                    color="#D4AF37",
                    size=22,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Text(
                    f"📅 Fecha: {fecha_texto}",
                    color="#888888",
                    size=12
                ),

                ft.Divider(height=10, color="transparent"),

                *tarjetas,

                ft.Divider(height=10, color="transparent"),

                ft.TextButton(
                    "← Escoger otra fecha",
                    on_click=lambda _: mostrar_paso1(),
                    style=ft.ButtonStyle(
                        color="#D4AF37"
                    )
                )
            ]
        )

        contenedor_principal.controls.clear()
        contenedor_principal.controls.append(paso2)

        page.update()

    # =========================
    # BOTÓN HORARIO
    # =========================
    def crear_boton_hora(hora):

        disponible = hora not in horarios_no_disponibles

        def seleccionar(_):

            if disponible:
                hora_seleccionada["value"] = hora
                mostrar_resumen()

        return ft.Container(
    width=75,
    height=40,
    alignment=ft.Alignment(0, 0),
            border_radius=10,
            bgcolor="#1A1A1A" if disponible else "#111111",
            border=ft.Border.all(
                1,
                "#D4AF37" if disponible else "#333333"
            ),
            on_click=seleccionar if disponible else None,
            ink=disponible,

            content=ft.Text(
                hora,
                color="white" if disponible else "#555555",
                weight=ft.FontWeight.BOLD
            )
        )

    # =========================
    # PASO 3 - HORARIOS
    # =========================
    def mostrar_paso3():

        fecha = fecha_seleccionada["value"]

        fecha_texto = (
            f"{fecha.day:02d}/"
            f"{fecha.month:02d}/"
            f"{fecha.year}"
        )

        # Obtener horarios disponibles para esta fecha
        horarios_disponibles_lista = obtener_horarios_disponibles(fecha_texto, horarios)

        # Crear grilla de 3 columnas
        horarios_grid_rows = []
        for i in range(0, len(horarios_disponibles_lista), 3):
            fila_horarios = ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=12,
                controls=[
                    crear_boton_hora(h)
                    for h in horarios_disponibles_lista[i:i+3]
                ]
            )
            horarios_grid_rows.append(fila_horarios)

        # Contenedor principal con estilo de lujo
        contenedor_horarios = ft.Container(
            width=350,
            border_radius=20,
            border=ft.Border.all(1.5, "#D4AF37"),
            bgcolor="#CC1a1a1a",
            padding=25,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20,
                controls=[
                    # Encabezado
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=10,
                        controls=[
                            ft.Icon(
                                ft.Icons.ACCESS_TIME,
                                color="#D4AF37",
                                size=24
                            ),
                            ft.Text(
                                "Selecciona un horario",
                                color="#D4AF37",
                                size=18,
                                weight=ft.FontWeight.BOLD
                            )
                        ]
                    ),

                    # Información de la cita
                    ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=8,
                        controls=[
                            ft.Text(
                                f"📅 {fecha_texto}",
                                color="white",
                                size=13
                            ),
                            ft.Text(
                                f"👨‍💼 {barbero_seleccionado['value']['nombre']}",
                                color="#D4AF37",
                                size=12,
                                weight=ft.FontWeight.BOLD
                            )
                        ]
                    ),

                    ft.Divider(height=1, color="#D4AF37"),

                    # Grilla de horarios
                    ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                        controls=horarios_grid_rows if horarios_grid_rows else [
                            ft.Text(
                                "Sin horarios disponibles",
                                color="white70"
                            )
                        ]
                    ),

                    # Botón de regreso
                    ft.TextButton(
                        "← Cambiar barbero",
                        on_click=lambda _: mostrar_paso2(),
                        style=ft.ButtonStyle(
                            color="#D4AF37"
                        )
                    )
                ]
            )
        )

        paso3 = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
            controls=[
                ft.Divider(height=20, color="transparent"),
                contenedor_horarios
            ]
        )

        contenedor_principal.controls.clear()
        contenedor_principal.controls.append(paso3)

        page.update()

    # =========================
    # CONFIRMAR CITA
    # =========================
    def confirmar_cita(_):

        fecha = fecha_seleccionada["value"]
        fecha_texto = (
            f"{fecha.day:02d}/"
            f"{fecha.month:02d}/"
            f"{fecha.year}"
        )

        hora = hora_seleccionada["value"]
        barbero = barbero_seleccionado["value"]["nombre"]
        servicio_final = servicio or "Servicio"

        # Guardar cita en archivo JSON
        guardar_cita(fecha_texto, hora, barbero, servicio_final)
        
        print("Cita confirmada y guardada")
        print("Fecha:", fecha_texto)
        print("Hora:", hora)
        print("Barbero:", barbero)
        print("Servicio:", servicio_final)

        navegar("/menu")

    # =========================
    # RESUMEN
    # =========================
    def mostrar_resumen():

        fecha = fecha_seleccionada["value"]

        fecha_texto = (
            f"{fecha.day:02d}/"
            f"{fecha.month:02d}/"
            f"{fecha.year}"
        )

        servicio_final = servicio or "Servicio"

        resumen = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,

            controls=[

                ft.Icon(
                    ft.Icons.CHECK_CIRCLE,
                    color="#D4AF37",
                    size=50
                ),

                ft.Text(
                    "Confirmar cita",
                    color="#D4AF37",
                    size=22,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Container(
                    padding=20,
                    border_radius=15,
                    bgcolor="#1A1A1A",
                    border=ft.Border.all(
                        2,
                        "#D4AF37"
                    ),

                    content=ft.Column(
                        spacing=12,

                        controls=[

                            ft.Text(
                                f"⭐ Servicio: {servicio_final}",
                                color="#D4AF37",
                                weight=ft.FontWeight.BOLD
                            ),

                            ft.Text(
                                f"📅 Fecha: {fecha_texto}",
                                color="white"
                            ),

                            ft.Text(
                                f"⏰ Hora: {hora_seleccionada['value']}",
                                color="white"
                            ),

                            ft.Text(
                                f"👨‍💼 Barbero: {barbero_seleccionado['value']['nombre']}",
                                color="white"
                            ),

                            ft.Text(
                                f"✨ Especialidad: {barbero_seleccionado['value']['especialidad']}",
                                color="#AAAAAA"
                            )
                        ]
                    )
                ),

                ft.FilledButton(
                    "AGENDAR CITA",
                    width=250,
                    height=50,
                    on_click=confirmar_cita,
                    style=ft.ButtonStyle(
                        color="black",
                        bgcolor="#D4AF37"
                    )
                ),

                ft.TextButton(
                    "← Cambiar horario",
                    on_click=lambda _: mostrar_paso3(),
                    style=ft.ButtonStyle(
                        color="#D4AF37"
                    )
                )
            ]
        )

        contenedor_principal.controls.clear()
        contenedor_principal.controls.append(resumen)

        page.update()

    # =========================
    # INICIAR
    # =========================
    mostrar_paso1()

    return ft.Container(
        content=contenedor_principal,
        width=350,
        padding=30,
        border_radius=25,
        bgcolor="#CC121212",
        border=ft.Border.all(
            1.5,
            "#D4AF37"
        )
    )
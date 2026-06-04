import flet as ft
from datetime import datetime, timedelta
from citas_manager import actualizar_cita, obtener_horarios_disponibles, obtener_cita_por_id


def ModificarCitaView(page, navegar, cita_id):
    """Vista para modificar una cita existente"""

    # Cargar la cita actual
    cita_actual = obtener_cita_por_id(cita_id)
    if not cita_actual:
        navegar("/citas_expandidas")
        return

    # =========================
    # VARIABLES
    # =========================
    fecha_seleccionada = {"value": datetime.strptime(cita_actual['fecha'], "%d/%m/%Y")}
    hora_seleccionada = {"value": cita_actual['hora']}
    barbero_seleccionado = {"value": next((b for b in [
        {"nombre": "Carlos Méndez", "especialidad": "Cortes modernos", "foto": "👨‍🦱"},
        {"nombre": "Miguel Ángel", "especialidad": "Barba y afeitado", "foto": "👨‍🦰"},
        {"nombre": "Roberto Silva", "especialidad": "Tintes y color", "foto": "👨‍🦲"}
    ] if b["nombre"] == cita_actual['barbero']), None)}
    
    paso_actual = {"value": 1}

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

    # =========================
    # CONTENEDOR PRINCIPAL
    # =========================
    contenedor_principal = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0,
        scroll=ft.ScrollMode.AUTO
    )

    # Indicador de progreso
    def crear_indicador_progreso():
        pasos = [
            ("Fecha", 1),
            ("Barbero", 2),
            ("Horario", 3),
            ("Confirmar", 4)
        ]
        
        indicadores = []
        for nombre, numero in pasos:
            es_actual = numero == paso_actual["value"]
            es_completado = numero < paso_actual["value"]
            
            color = "#D4AF37" if es_actual else ("#0A0A0A" if es_completado else "#555555")
            
            indicadores.append(
                ft.Container(
                    width=60,
                    height=60,
                    border_radius=30,
                    bgcolor=color,
                    border=ft.Border.all(2, "#D4AF37" if es_actual else "#555555"),
                    alignment=ft.Alignment(0, 0),
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Text(
                                str(numero),
                                color="black" if es_actual else ("white" if es_completado else "white70"),
                                size=16,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                nombre,
                                color="black" if es_actual else ("white" if es_completado else "white70"),
                                size=9,
                                text_align=ft.TextAlign.CENTER
                            )
                        ]
                    )
                )
            )
        
        return ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=indicadores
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
        paso_actual["value"] = 1
        
        paso1 = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            controls=[
                crear_indicador_progreso(),
                ft.Divider(height=15, color="transparent"),
                ft.Icon(
                    ft.Icons.CALENDAR_MONTH,
                    color="#D4AF37",
                    size=50
                ),
                ft.Text(
                    "Cambiar Fecha",
                    color="white",
                    size=22,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Container(
                    padding=15,
                    border_radius=10,
                    bgcolor="#1E1E1E",
                    border=ft.Border.all(1, "#D4AF37"),
                    content=ft.Text(
                        fecha_seleccionada["value"].strftime("%A, %d de %B de %Y"),
                        color="#D4AF37",
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER
                    )
                ),
                ft.Divider(height=15, color="transparent"),
                ft.FilledButton(
                    "Cambiar Fecha",
                    width=250,
                    height=50,
                    on_click=abrir_calendario,
                    style=ft.ButtonStyle(
                        color="black",
                        bgcolor="#D4AF37"
                    )
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        ft.TextButton(
                            "← Atrás",
                            on_click=lambda _: navegar("/citas_expandidas")
                        ),
                        ft.FilledButton(
                            "Continuar →",
                            width=150,
                            on_click=lambda _: mostrar_paso2(),
                            style=ft.ButtonStyle(
                                color="black",
                                bgcolor="#D4AF37"
                            )
                        )
                    ]
                )
            ]
        )
        contenedor_principal.controls.clear()
        contenedor_principal.controls.append(paso1)
        contenedor_principal.update()

    # =========================
    # PASO 2 - BARBERO
    # =========================
    def crear_tarjeta_barbero(barbero):
        es_seleccionado = barbero_seleccionado["value"] and barbero["nombre"] == barbero_seleccionado["value"]["nombre"]
        
        tarjeta = ft.Container(
            width=280,
            height=120,
            border_radius=15,
            border=ft.Border.all(2, "#D4AF37" if es_seleccionado else "#555555"),
            bgcolor="#1E1E1E" if not es_seleccionado else "#2A2A2A",
            on_click=lambda _: (
                barbero_seleccionado.update({"value": barbero}),
                mostrar_paso2()
            ),
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=8,
                controls=[
                    ft.Text(
                        barbero['foto'],
                        size=30
                    ),
                    ft.Text(
                        barbero['nombre'],
                        color="white",
                        size=14,
                        weight=ft.FontWeight.BOLD
                    ),
                    ft.Text(
                        f"⭐ {barbero['especialidad']}",
                        color="#AAAAAA",
                        size=11
                    ),
                    (
                        ft.Text(
                            "✓ Seleccionado",
                            color="#D4AF37",
                            size=10,
                            weight=ft.FontWeight.BOLD
                        )
                        if es_seleccionado else ft.Container(height=0)
                    )
                ]
            )
        )
        return tarjeta

    def mostrar_paso2():
        paso_actual["value"] = 2
        
        paso2 = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            controls=[
                crear_indicador_progreso(),
                ft.Divider(height=15, color="transparent"),
                ft.Icon(
                    ft.Icons.PERSON,
                    color="#D4AF37",
                    size=50
                ),
                ft.Text(
                    "Selecciona tu Barbero",
                    color="white",
                    size=22,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Text(
                    f"Fecha: {fecha_seleccionada['value'].strftime('%d/%m/%Y')}",
                    color="white70",
                    size=12
                ),
                ft.Divider(height=15, color="transparent"),
                ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=12,
                    controls=[crear_tarjeta_barbero(b) for b in barberos]
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        ft.TextButton(
                            "← Atrás",
                            on_click=lambda _: mostrar_paso1()
                        ),
                        ft.FilledButton(
                            "Continuar →",
                            width=150,
                            on_click=lambda _: mostrar_paso3(),
                            style=ft.ButtonStyle(
                                color="black",
                                bgcolor="#D4AF37"
                            )
                        )
                    ]
                )
            ]
        )
        contenedor_principal.controls.clear()
        contenedor_principal.controls.append(paso2)
        contenedor_principal.update()

    # =========================
    # PASO 3 - HORARIO
    # =========================
    def mostrar_paso3():
        paso_actual["value"] = 3
        
        fecha_texto = fecha_seleccionada["value"].strftime("%d/%m/%Y")
        horarios_disponibles = obtener_horarios_disponibles(fecha_texto, horarios)

        # Crear grid de horarios en 3 columnas
        horarios_grid_rows = []
        for i in range(0, len(horarios_disponibles), 3):
            fila = ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=12,
                controls=[
                    ft.Container(
                        width=80,
                        height=45,
                        alignment=ft.Alignment(0, 0),
                        border_radius=10,
                        border=ft.Border.all(
                            2 if hora == hora_seleccionada["value"] else 1,
                            "#D4AF37"
                        ),
                        bgcolor="#2A2A2A" if hora == hora_seleccionada["value"] else "#1A1A1A",
                        ink=True,
                        on_click=lambda _, h=hora: (
                            hora_seleccionada.update({"value": h}),
                            mostrar_paso4()
                        ),
                        content=ft.Text(
                            hora,
                            color="#D4AF37" if hora == hora_seleccionada["value"] else "white",
                            size=13,
                            weight=ft.FontWeight.BOLD
                        )
                    )
                    for hora in horarios_disponibles[i:i+3]
                ]
            )
            horarios_grid_rows.append(fila)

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
                                ft.Icons.SCHEDULE,
                                color="#D4AF37",
                                size=24
                            ),
                            ft.Text(
                                "Selecciona la Hora",
                                color="#D4AF37",
                                size=18,
                                weight=ft.FontWeight.BOLD
                            )
                        ]
                    ),

                    # Información de la cita
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=20,
                        controls=[
                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text("Fecha", color="white70", size=11),
                                    ft.Text(fecha_texto, color="#D4AF37", size=12, weight=ft.FontWeight.BOLD)
                                ]
                            ),
                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text("Barbero", color="white70", size=11),
                                    ft.Text(barbero_seleccionado["value"]["nombre"], color="#D4AF37", size=12, weight=ft.FontWeight.BOLD)
                                ]
                            )
                        ]
                    ),

                    ft.Divider(height=1, color="#D4AF37"),

                    # Grilla de horarios
                    ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                        controls=horarios_grid_rows if horarios_grid_rows else [
                            ft.Text("No hay horarios disponibles", color="white70")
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
            spacing=20,
            controls=[
                crear_indicador_progreso(),
                ft.Divider(height=15, color="transparent"),
                contenedor_horarios,
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        ft.TextButton(
                            "← Atrás",
                            on_click=lambda _: mostrar_paso2()
                        ),
                        ft.FilledButton(
                            "Continuar →",
                            width=150,
                            on_click=lambda _: mostrar_paso4(),
                            style=ft.ButtonStyle(
                                color="black",
                                bgcolor="#D4AF37"
                            )
                        )
                    ]
                )
            ]
        )
        contenedor_principal.controls.clear()
        contenedor_principal.controls.append(paso3)
        contenedor_principal.update()

    # =========================
    # PASO 4 - CONFIRMACIÓN
    # =========================
    def confirmar_cita(_):
        if not fecha_seleccionada["value"] or not hora_seleccionada["value"] or not barbero_seleccionado["value"]:
            return

        fecha_texto = fecha_seleccionada["value"].strftime("%d/%m/%Y")
        hora = hora_seleccionada["value"]
        barbero = barbero_seleccionado["value"]["nombre"]
        servicio = "Servicio"

        actualizar_cita(cita_id, fecha_texto, hora, barbero, servicio)
        print(f"Cita modificada:")
        print(f"Fecha: {fecha_texto}")
        print(f"Hora: {hora}")
        print(f"Barbero: {barbero}")
        navegar("/citas_expandidas")

    def mostrar_paso4():
        paso_actual["value"] = 4
        
        paso4 = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            controls=[
                crear_indicador_progreso(),
                ft.Divider(height=15, color="transparent"),
                ft.Icon(
                    ft.Icons.CHECK_CIRCLE,
                    color="#D4AF37",
                    size=50
                ),
                ft.Text(
                    "Confirma los Cambios",
                    color="white",
                    size=22,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Divider(height=20, color="transparent"),
                ft.Container(
                    padding=20,
                    border_radius=15,
                    border=ft.Border.all(2, "#D4AF37"),
                    bgcolor="#1E1E1E",
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Text(
                                "Detalles de tu Cita",
                                color="#D4AF37",
                                size=14,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.Icon(ft.Icons.CALENDAR_MONTH, color="#D4AF37", size=22),
                                    ft.Column(
                                        spacing=2,
                                        controls=[
                                            ft.Text("Fecha", color="white70", size=11),
                                            ft.Text(
                                                fecha_seleccionada["value"].strftime("%d/%m/%Y"),
                                                color="white",
                                                size=14,
                                                weight=ft.FontWeight.BOLD
                                            )
                                        ]
                                    )
                                ]
                            ),
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.Icon(ft.Icons.SCHEDULE, color="#D4AF37", size=22),
                                    ft.Column(
                                        spacing=2,
                                        controls=[
                                            ft.Text("Hora", color="white70", size=11),
                                            ft.Text(
                                                hora_seleccionada["value"],
                                                color="white",
                                                size=14,
                                                weight=ft.FontWeight.BOLD
                                            )
                                        ]
                                    )
                                ]
                            ),
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.Icon(ft.Icons.PERSON, color="#D4AF37", size=22),
                                    ft.Column(
                                        spacing=2,
                                        controls=[
                                            ft.Text("Barbero", color="white70", size=11),
                                            ft.Text(
                                                barbero_seleccionado["value"]["nombre"],
                                                color="white",
                                                size=14,
                                                weight=ft.FontWeight.BOLD
                                            )
                                        ]
                                    )
                                ]
                            ),
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.Icon(ft.Icons.CONTENT_CUT, color="#D4AF37", size=22),
                                    ft.Column(
                                        spacing=2,
                                        controls=[
                                            ft.Text("Servicio", color="white70", size=11),
                                            ft.Text(
                                                "Servicio",
                                                color="white",
                                                size=14,
                                                weight=ft.FontWeight.BOLD
                                            )
                                        ]
                                    )
                                ]
                            )
                        ]
                    )
                ),
                ft.FilledButton(
                    "Guardar Cambios",
                    width=250,
                    height=50,
                    on_click=confirmar_cita,
                    style=ft.ButtonStyle(
                        color="black",
                        bgcolor="#D4AF37"
                    )
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        ft.TextButton(
                            "← Regresar",
                            on_click=lambda _: mostrar_paso3()
                        )
                    ]
                )
            ]
        )
        contenedor_principal.controls.clear()
        contenedor_principal.controls.append(paso4)
        contenedor_principal.update()

    # =========================
    # PANTALLA INICIAL
    # =========================
    
    # Construir el primer paso
    paso1 = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20,
        controls=[
            crear_indicador_progreso(),
            ft.Divider(height=15, color="transparent"),
            ft.Icon(
                ft.Icons.CALENDAR_MONTH,
                color="#D4AF37",
                size=50
            ),
            ft.Text(
                "Cambiar Fecha",
                color="white",
                size=22,
                weight=ft.FontWeight.BOLD
            ),
            ft.Container(
                padding=15,
                border_radius=10,
                bgcolor="#1E1E1E",
                border=ft.Border.all(1, "#D4AF37"),
                content=ft.Text(
                    fecha_seleccionada["value"].strftime("%A, %d de %B de %Y"),
                    color="#D4AF37",
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER
                )
            ),
            ft.Divider(height=15, color="transparent"),
            ft.FilledButton(
                "Cambiar Fecha",
                width=250,
                height=50,
                on_click=abrir_calendario,
                style=ft.ButtonStyle(
                    color="black",
                    bgcolor="#D4AF37"
                )
            ),
            ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=10,
                controls=[
                    ft.TextButton(
                        "← Atrás",
                        on_click=lambda _: navegar("/citas_expandidas")
                    ),
                    ft.FilledButton(
                        "Continuar →",
                        width=150,
                        on_click=lambda _: mostrar_paso2(),
                        style=ft.ButtonStyle(
                            color="black",
                            bgcolor="#D4AF37"
                        )
                    )
                ]
            )
        ]
    )
    
    contenedor_principal.controls.append(paso1)
    
    return ft.Container(
        expand=True,
        padding=20,
        bgcolor="transparent",
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=15,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.START,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.ARROW_BACK,
                            icon_color="#D4AF37",
                            on_click=lambda _: navegar("/citas_expandidas")
                        )
                    ]
                ),
                ft.Text(
                    "Modificar Cita",
                    color="#D4AF37",
                    size=28,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Divider(height=10, color="transparent"),
                contenedor_principal
            ]
        )
    )

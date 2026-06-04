import flet as ft
from citas_manager import cargar_citas, cancelar_cita


def CitasExpandidasView(navegar):
    """Vista para mostrar todas las citas en detalle con opciones de editar y eliminar"""
    
    def eliminar_cita(cita_id):
        """Elimina una cita y vuelve al menú"""
        cancelar_cita(cita_id)
        navegar("/menu")
    
    # Construir lista de citas
    citas_controles = []
    citas = cargar_citas()
    
    if not citas:
        # Si no hay citas, mostrar mensaje vacío
        citas_controles.append(
            ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20,
                controls=[
                    ft.Icon(
                        ft.Icons.CALENDAR_MONTH,
                        size=60,
                        color="#D4AF37"
                    ),
                    ft.Text(
                        "No tienes citas agendadas",
                        color="white",
                        size=18,
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER
                    ),
                    ft.Text(
                        "¡Agenda una nueva cita para continuar!",
                        color="white70",
                        size=14,
                        text_align=ft.TextAlign.CENTER
                    ),
                    ft.FilledButton(
                        "Agendar cita",
                        icon=ft.Icons.CALENDAR_MONTH,
                        width=200,
                        on_click=lambda _: navegar("/agendar"),
                        style=ft.ButtonStyle(
                            color="black",
                            bgcolor="#D4AF37"
                        )
                    )
                ]
            )
        )
    else:
        # Mostrar cada cita con opciones
        for i, cita in enumerate(citas, 1):
            cita_row = ft.Container(
                padding=16,
                border_radius=12,
                bgcolor="#2A2A2A",
                border=ft.Border.all(1, "#555555"),
                content=ft.Column(
                    spacing=12,
                    controls=[
                        # Número y fecha principal
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.START,
                            controls=[
                                ft.Column(
                                    spacing=6,
                                    expand=True,
                                    controls=[
                                        ft.Text(
                                            f"Cita #{i}",
                                            color="#D4AF37",
                                            size=12,
                                            weight=ft.FontWeight.BOLD
                                        ),
                                        ft.Text(
                                            f"📅 {cita['fecha']} • ⏰ {cita['hora']}",
                                            color="white",
                                            size=14,
                                            weight=ft.FontWeight.BOLD
                                        )
                                    ]
                                ),
                                ft.Text(
                                    f"ID: {cita['id'][-4:]}",
                                    color="white40",
                                    size=10
                                )
                            ]
                        ),
                        
                        # Barbero
                        ft.Row(
                            spacing=10,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(
                                    ft.Icons.PERSON,
                                    size=20,
                                    color="#D4AF37"
                                ),
                                ft.Column(
                                    spacing=2,
                                    controls=[
                                        ft.Text(
                                            "Barbero",
                                            color="white70",
                                            size=11
                                        ),
                                        ft.Text(
                                            cita['barbero'],
                                            color="white",
                                            size=13,
                                            weight=ft.FontWeight.BOLD
                                        )
                                    ]
                                )
                            ]
                        ),
                        
                        # Servicio
                        ft.Row(
                            spacing=10,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(
                                    ft.Icons.CONTENT_CUT,
                                    size=20,
                                    color="#D4AF37"
                                ),
                                ft.Column(
                                    spacing=2,
                                    controls=[
                                        ft.Text(
                                            "Servicio",
                                            color="white70",
                                            size=11
                                        ),
                                        ft.Text(
                                            cita['servicio'],
                                            color="white",
                                            size=13,
                                            weight=ft.FontWeight.BOLD
                                        )
                                    ]
                                )
                            ]
                        ),
                        
                        # Botones de acción
                        ft.Row(
                            spacing=10,
                            controls=[
                                # Botón editar (lápiz)
                                ft.Container(
                                    width=45,
                                    height=45,
                                    alignment=ft.Alignment(0, 0),
                                    border_radius=22.5,
                                    bgcolor="#FFA500",
                                    ink=True,
                                    tooltip="Modificar cita",
                                    on_click=lambda _, cid=cita['id']: navegar(f"/modificar_cita?id={cid}"),
                                    content=ft.Icon(
                                        ft.Icons.EDIT,
                                        color="white",
                                        size=22
                                    )
                                ),
                                # Botón eliminar (basura)
                                ft.Container(
                                    width=45,
                                    height=45,
                                    alignment=ft.Alignment(0, 0),
                                    border_radius=22.5,
                                    bgcolor="#FF6B6B",
                                    ink=True,
                                    tooltip="Eliminar cita",
                                    on_click=lambda _, cid=cita['id']: eliminar_cita(cid),
                                    content=ft.Icon(
                                        ft.Icons.DELETE,
                                        color="white",
                                        size=22
                                    )
                                )
                            ]
                        )
                    ]
                )
            )
            citas_controles.append(cita_row)
    
    return ft.Container(
        expand=True,
        padding=20,
        bgcolor="transparent",
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=20,
            controls=[
                # Encabezado con botón atrás
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.ARROW_BACK,
                            icon_color="#D4AF37",
                            on_click=lambda _: navegar("/menu")
                        ),
                        ft.Text(
                            "Mis Citas Agendadas",
                            color="#D4AF37",
                            size=24,
                            weight=ft.FontWeight.BOLD
                        ),
                        ft.Container(width=40)  # Espaciador para mantener centrado
                    ]
                ),
                
                # Línea divisora
                ft.Container(
                    width=50,
                    height=2,
                    bgcolor="#D4AF37",
                    border_radius=1
                ),
                
                # Lista de citas
                ft.Column(
                    spacing=12,
                    controls=citas_controles
                )
            ]
        )
    )

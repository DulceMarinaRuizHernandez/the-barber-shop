import flet as ft
from datetime import datetime

def RegistroView(navegar):

    txt_nombre = ft.TextField(
        label="Nombre completo",
        border_color="#D4AF37",
        label_style=ft.TextStyle(color="#D4AF37"),
        text_style=ft.TextStyle(color="white"),
        cursor_color="#D4AF37"
    )

    txt_telefono = ft.TextField(
        label="Teléfono",
        border_color="#D4AF37",
        label_style=ft.TextStyle(color="#D4AF37"),
        text_style=ft.TextStyle(color="white"),
        cursor_color="#D4AF37",
        keyboard_type=ft.KeyboardType.PHONE
    )

    txt_correo = ft.TextField(
        label="Correo electrónico",
        border_color="#D4AF37",
        label_style=ft.TextStyle(color="#D4AF37"),
        text_style=ft.TextStyle(color="white"),
        cursor_color="#D4AF37",
        keyboard_type=ft.KeyboardType.EMAIL
    )

    txt_fecha = ft.TextField(
        label="Fecha de nacimiento",
        border_color="#D4AF37",
        label_style=ft.TextStyle(color="#D4AF37"),
        text_style=ft.TextStyle(color="white"),
        cursor_color="#D4AF37",
        read_only=True,
        hint_text="Selecciona tu fecha",
        hint_style=ft.TextStyle(color="#888888")
    )

    def fecha_seleccionada(e):
        if e.control.value:
            fecha = e.control.value
            txt_fecha.value = f"{fecha.day:02d}/{fecha.month:02d}/{fecha.year}"
            txt_fecha.update()

    date_picker = ft.DatePicker(
        on_change=fecha_seleccionada,
        first_date=datetime(1940, 1, 1),
        last_date=datetime(2010, 12, 31)
    )

    def abrir_fecha(_):
        date_picker.open = True
        date_picker.update()

    txt_password = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        border_color="#D4AF37",
        label_style=ft.TextStyle(color="#D4AF37"),
        text_style=ft.TextStyle(color="white"),
        cursor_color="#D4AF37"
    )

    txt_confirmar = ft.TextField(
        label="Confirmar contraseña",
        password=True,
        can_reveal_password=True,
        border_color="#D4AF37",
        label_style=ft.TextStyle(color="#D4AF37"),
        text_style=ft.TextStyle(color="white"),
        cursor_color="#D4AF37"
    )

    txt_error = ft.Text(
        "",
        color="red",
        size=12,
        visible=False
    )

    def registrar(_):
        if not txt_nombre.value or not txt_telefono.value or not txt_correo.value or not txt_fecha.value or not txt_password.value or not txt_confirmar.value:
            txt_error.value = "Por favor llena todos los campos."
            txt_error.visible = True
            txt_error.update()
            return
        if txt_password.value != txt_confirmar.value:
            txt_error.value = "Las contraseñas no coinciden."
            txt_error.visible = True
            txt_error.update()
            return
        navegar("/menu")

    btn_registrar = ft.FilledButton(
        "CREAR CUENTA",
        width=250,
        height=45,
        on_click=registrar,
        style=ft.ButtonStyle(
            color="black",
            bgcolor="#D4AF37"
        )
    )

    campo_fecha = ft.Container(
        content=ft.Row(
            controls=[
                ft.Container(content=txt_fecha, expand=True),
                ft.IconButton(
                    ft.Icons.CALENDAR_MONTH,
                    icon_color="#D4AF37",
                    on_click=abrir_fecha
                )
            ]
        ),
        border=ft.Border.all(1, "#D4AF37"),
        border_radius=5,
        padding=ft.padding.only(left=10)
    )

    columna = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=15,
        tight=True,
        scroll=ft.ScrollMode.AUTO,
        controls=[
            date_picker,
            ft.Icon(ft.Icons.PERSON_ADD, color="#D4AF37", size=50),
            ft.Text(
                "NUEVO CLIENTE",
                color="#D4AF37",
                size=22,
                weight=ft.FontWeight.BOLD
            ),
            ft.Divider(height=5, color="transparent"),
            txt_nombre,
            txt_telefono,
            txt_correo,
            campo_fecha,
            txt_password,
            txt_confirmar,
            txt_error,
            ft.Divider(height=5, color="transparent"),
            btn_registrar,
            ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.LOCK, color="#D4AF37", size=13),
                    ft.Text(
                        "Tus datos están protegidos y son confidenciales",
                        color="#888888",
                        size=11
                    )
                ]
            ),
            ft.TextButton(
                "¿Ya tienes cuenta? Inicia sesión",
                on_click=lambda _: navegar("/"),
                style=ft.ButtonStyle(color="#D4AF37")
            )
        ]
    )

    return ft.Container(
        content=columna,
        width=320,
        padding=35,
        border_radius=25,
        bgcolor="#CC121212",
        border=ft.Border.all(1.5, "#D4AF37")
    )
import flet as ft

def LoginView(navegar):

    txt_user = ft.TextField(
        label="Usuario",
        border_color="#D4AF37",
        label_style=ft.TextStyle(color="#D4AF37"),
        text_style=ft.TextStyle(color="white"),
        cursor_color="#D4AF37"
    )

    txt_password = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        border_color="#D4AF37",
        label_style=ft.TextStyle(color="#D4AF37"),
        text_style=ft.TextStyle(color="white"),
        cursor_color="#D4AF37"
    )

    btn_login = ft.FilledButton(
        "INICIAR SESIÓN",
        width=250,
        height=45,
        on_click=lambda _: navegar("/menu"),
        style=ft.ButtonStyle(
            color="black",
            bgcolor="#D4AF37"
        )
    )

    columna = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20,
        tight=True,

        controls=[

            ft.Icon(
                ft.Icons.CONTENT_CUT,
                color="#D4AF37",
                size=50
            ),

            ft.Text(
                "THE BARBER SHOP",
                color="#D4AF37",
                size=22,
                weight=ft.FontWeight.BOLD
            ),

            ft.Divider(
                height=10,
                color="transparent"
            ),

            txt_user,

            txt_password,

            ft.Divider(
                height=10,
                color="transparent"
            ),

            btn_login,

            ft.TextButton(
                "¿No tienes cuenta? Regístrate",
                on_click=lambda _: navegar("/registro"),
                style=ft.ButtonStyle(
                    color="#D4AF37"
                )
            )
        ]
    )

    return ft.Container(
        content=columna,
        width=300,
        padding=35,
        border_radius=25,
        bgcolor="#CC121212",
        border=ft.Border.all(1.5, "#D4AF37")
    )
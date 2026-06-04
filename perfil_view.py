import flet as ft


def PerfilView(navegar):

    datos = {
        "nombre": "Carlos Ramírez",
        "correo": "carlos@gmail.com",
        "telefono": "2721234567",
        "fecha": "15/08/2004",
        "password": "1234"
    }

    modo_edicion = {"value": False}
    modo_password = {"value": False}

    contenedor_principal = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=18,
        scroll=ft.ScrollMode.AUTO
    )

    txt_mensaje = ft.Text("", size=13, color="#D4AF37")

    def actualizar():
        contenedor_principal.controls.clear()
        contenedor_principal.controls.append(crear_vista())
        

    def input_campo(label, valor, password=False):
        return ft.TextField(
            label=label,
            value=valor,
            password=password,
            can_reveal_password=password,
            width=330,
            border_color="#D4AF37",
            focused_border_color="#D4AF37",
            label_style=ft.TextStyle(color="#D4AF37"),
            text_style=ft.TextStyle(color="white"),
            cursor_color="#D4AF37"
        )

    def tarjeta_perfil(icono, titulo, valor):
        icono_obj = ft.Icon(icono, size=38, color="#D4AF37")
        titulo_obj = ft.Text(titulo, color="#D4AF37", size=12, weight=ft.FontWeight.BOLD)
        valor_obj = ft.Text(valor, color="white", size=15, weight=ft.FontWeight.BOLD)

        card = ft.Container(
            width=330,
            height=100,
            padding=18,
            border_radius=20,
            bgcolor="#1E1E1E",
            border=ft.Border.all(2, "#D4AF37"),
            content=ft.Row(
                spacing=18,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    icono_obj,
                    ft.Column(
                        spacing=5,
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            titulo_obj,
                            valor_obj
                        ]
                    )
                ]
            )
        )

        def hover(e):
            if e.data == "true":
                card.bgcolor = "#D4AF37"
                icono_obj.color = "black"
                titulo_obj.color = "black"
                valor_obj.color = "black"
            else:
                card.bgcolor = "#1E1E1E"
                icono_obj.color = "#D4AF37"
                titulo_obj.color = "#D4AF37"
                valor_obj.color = "white"

            card.update()

        card.on_hover = hover
        return card

    def crear_vista_normal():
        return [
            tarjeta_perfil(
                ft.Icons.PERSON,
                "Nombre completo",
                datos["nombre"]
            ),

            tarjeta_perfil(
                ft.Icons.EMAIL,
                "Correo electrónico",
                datos["correo"]
            ),

            tarjeta_perfil(
                ft.Icons.PHONE,
                "Teléfono",
                datos["telefono"]
            ),

            tarjeta_perfil(
                ft.Icons.CALENDAR_MONTH,
                "Fecha de nacimiento",
                datos["fecha"]
            ),

            ft.Divider(height=10, color="transparent"),

            ft.FilledButton(
                "Editar perfil",
                icon=ft.Icons.EDIT,
                width=260,
                height=45,
                on_click=activar_edicion,
                style=ft.ButtonStyle(
                    color="black",
                    bgcolor="#D4AF37"
                )
            ),

            ft.OutlinedButton(
                "Cambiar contraseña",
                icon=ft.Icons.LOCK,
                width=260,
                height=45,
                on_click=activar_password,
                style=ft.ButtonStyle(
                    color="#D4AF37",
                    side=ft.BorderSide(1, "#D4AF37")
                )
            ),

            ft.ElevatedButton(
                "Cerrar sesión",
                icon=ft.Icons.LOGOUT,
                width=260,
                height=45,
                bgcolor="#8B0000",
                color="white",
                on_click=lambda _: navegar("/")
            )
        ]

    def crear_vista_editar():
        txt_nombre = input_campo("Nombre completo", datos["nombre"])
        txt_correo = input_campo("Correo electrónico", datos["correo"])
        txt_telefono = input_campo("Teléfono", datos["telefono"])
        txt_fecha = input_campo("Fecha de nacimiento", datos["fecha"])

        def guardar(_):
            if not txt_nombre.value or not txt_correo.value or not txt_telefono.value or not txt_fecha.value:
                txt_mensaje.value = "No puedes dejar campos vacíos."
                txt_mensaje.color = "red"
                txt_mensaje.update()
                return

            datos["nombre"] = txt_nombre.value
            datos["correo"] = txt_correo.value
            datos["telefono"] = txt_telefono.value
            datos["fecha"] = txt_fecha.value

            modo_edicion["value"] = False
            txt_mensaje.value = "Perfil actualizado correctamente."
            txt_mensaje.color = "#D4AF37"
            actualizar()

        def cancelar(_):
            modo_edicion["value"] = False
            txt_mensaje.value = ""
            actualizar()

        return [
            txt_nombre,
            txt_correo,
            txt_telefono,
            txt_fecha,

            ft.FilledButton(
                "Guardar cambios",
                icon=ft.Icons.SAVE,
                width=260,
                height=45,
                on_click=guardar,
                style=ft.ButtonStyle(
                    color="black",
                    bgcolor="#D4AF37"
                )
            ),

            ft.TextButton(
                "Cancelar",
                on_click=cancelar,
                style=ft.ButtonStyle(
                    color="#D4AF37"
                )
            )
        ]

    def crear_vista_password():
        txt_actual = input_campo("Contraseña actual", "", password=True)
        txt_nueva = input_campo("Nueva contraseña", "", password=True)
        txt_confirmar = input_campo("Confirmar nueva contraseña", "", password=True)

        def guardar_password(_):
            if not txt_actual.value or not txt_nueva.value or not txt_confirmar.value:
                txt_mensaje.value = "Llena todos los campos."
                txt_mensaje.color = "red"
                txt_mensaje.update()
                return

            if txt_actual.value != datos["password"]:
                txt_mensaje.value = "La contraseña actual no es correcta."
                txt_mensaje.color = "red"
                txt_mensaje.update()
                return

            if txt_nueva.value != txt_confirmar.value:
                txt_mensaje.value = "Las contraseñas no coinciden."
                txt_mensaje.color = "red"
                txt_mensaje.update()
                return

            datos["password"] = txt_nueva.value
            modo_password["value"] = False
            txt_mensaje.value = "Contraseña actualizada correctamente."
            txt_mensaje.color = "#D4AF37"
            actualizar()

        def cancelar(_):
            modo_password["value"] = False
            txt_mensaje.value = ""
            actualizar()

        return [
            txt_actual,
            txt_nueva,
            txt_confirmar,

            ft.FilledButton(
                "Guardar contraseña",
                icon=ft.Icons.SAVE,
                width=260,
                height=45,
                on_click=guardar_password,
                style=ft.ButtonStyle(
                    color="black",
                    bgcolor="#D4AF37"
                )
            ),

            ft.TextButton(
                "Cancelar",
                on_click=cancelar,
                style=ft.ButtonStyle(
                    color="#D4AF37"
                )
            )
        ]

    def activar_edicion(_):
        modo_edicion["value"] = True
        modo_password["value"] = False
        txt_mensaje.value = ""
        actualizar()

    def activar_password(_):
        modo_password["value"] = True
        modo_edicion["value"] = False
        txt_mensaje.value = ""
        actualizar()

    def crear_vista():
        controles = [
            ft.Row(
                alignment=ft.MainAxisAlignment.START,
                controls=[
                    ft.IconButton(
                        icon=ft.Icons.ARROW_BACK,
                        icon_color="#D4AF37",
                        icon_size=30,
                        on_click=lambda _: navegar("/menu")
                    )
                ]
            ),

            ft.CircleAvatar(
                radius=58,
                bgcolor="#D4AF37",
                content=ft.Icon(
                    ft.Icons.PERSON,
                    size=65,
                    color="black"
                )
            ),

            ft.Text(
                "Mi Perfil",
                color="#D4AF37",
                size=30,
                weight=ft.FontWeight.W_900
            ),

            ft.Text(
                "Cliente",
                color="white70",
                size=14
            ),

            txt_mensaje,

            ft.Divider(height=10, color="transparent"),
        ]

        if modo_edicion["value"]:
            controles.extend(crear_vista_editar())
        elif modo_password["value"]:
            controles.extend(crear_vista_password())
        else:
            controles.extend(crear_vista_normal())

        return ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=18,
            scroll=ft.ScrollMode.AUTO,
            controls=controles
        )

    actualizar()

    return ft.Container(
        expand=True,
        padding=25,
        bgcolor="transparent",
        content=contenedor_principal
    )
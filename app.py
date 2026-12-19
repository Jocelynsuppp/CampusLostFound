
import flet as ft
from pathlib import Path

from database import connect_database
from dashboard import show_dashboard


MAROON = "#800020"
SELECTED = "#A52A46"
WHITE = "#FFFFFF"
BACKGROUND = "#F6F7F9"


def main(page: ft.Page):

    page.title = "UTM Campus Lost & Found"
    page.padding = 0
    page.bgcolor = BACKGROUND
    page.theme_mode = ft.ThemeMode.LIGHT

    supabase = None
    selected_page = "Dashboard"

    # Main Layout
    sidebar = ft.Container(
        width=260,
        bgcolor=MAROON,
        padding=20
    )

    main_content = ft.Container(
        expand=True,
        padding=30
    )

    # ==============================
    # Navigation Button
    # ==============================

    def nav_button(name, icon):

        locked = supabase is None

        if locked:
            text_color = "#D9A0AF"
            background = MAROON
        else:
            text_color = WHITE

            if selected_page == name:
                background = SELECTED
            else:
                background = MAROON

        controls = [
            ft.Icon(
                icon,
                color=text_color,
                size=20
            ),

            ft.Text(
                name,
                color=text_color,
                size=14,
                expand=True
            )
        ]

        if locked:

            controls.append(
                ft.Icon(
                    ft.Icons.LOCK,
                    color="#D9A0AF",
                    size=15
                )
            )

        return ft.Container(
            bgcolor=background,
            border_radius=8,
            padding=12,
            height=48,

            content=ft.Row(
                controls=controls,
                spacing=10
            ),

            on_click=(
                None if locked
                else lambda e: change_page(name)
            )
        )

    # ==============================
    # Sidebar
    # ==============================

    def update_sidebar():

        controls = [

            ft.Container(
                content=ft.Image(
                    src="utm_logo.png",
                    width=180,
                    height=65,
                    fit=ft.BoxFit.CONTAIN
                )
            ),

            ft.Text(
                "CAMPUS LOST & FOUND",
                color=WHITE,
                size=14,
                weight=ft.FontWeight.BOLD
            ),

            ft.Text(
                "MANAGEMENT SYSTEM",
                color="#F1D6DE",
                size=11
            ),

            ft.Divider(color="#B86A80"),

            nav_button(
                "Dashboard",
                ft.Icons.DASHBOARD
            ),

            nav_button(
                "Reports",
                ft.Icons.DESCRIPTION
            ),

            nav_button(
                "Possible Matches",
                ft.Icons.SEARCH
            ),

            ft.Container(expand=True),

            ft.Text(
                "Campus Support",
                color=WHITE,
                weight=ft.FontWeight.BOLD
            ),

            ft.Text(
                "Contact UTM Student Affairs",
                color="#F1D6DE",
                size=12
            )
        ]

        # Only display Logout after login
        if supabase is not None:

            controls.extend([

                ft.Divider(color="#B86A80"),

                ft.Button(
                    content="Logout",
                    icon=ft.Icons.LOGOUT,
                    color=WHITE,
                    icon_color=WHITE,
                    bgcolor=SELECTED,
                    on_click=logout
                )
            ])

        sidebar.content = ft.Column(
            controls=controls,
            spacing=12
        )

    # ==============================
    # Admin Login
    # ==============================

    def show_login():

        email = ft.TextField(
            label="Email",
            width=330
        )

        password = ft.TextField(
            label="Password",
            password=True,
            can_reveal_password=True,
            width=330
        )

        message = ft.Text(
            "",
            color="red",
            size=12
        )

        def login(e):

            nonlocal supabase

            if not email.value or not password.value:

                message.value = (
                    "Please complete all fields."
                )

                page.update()
                return

            try:

                client = connect_database()

                client.auth.sign_in_with_password({
                    "email": email.value.strip(),
                    "password": password.value
                })

                profile = (
                    client.table("users")
                    .select("role")
                    .execute()
                )

                if (
                    not profile.data
                    or profile.data[0]["role"] != "Admin"
                ):

                    client.auth.sign_out()

                    message.value = "Admin access denied."

                    page.update()
                    return

                supabase = client

            except Exception:

                message.value = (
                    "Login failed. Check your credentials "
                    "or database connection."
                )

                page.update()
                return

            change_page("Dashboard")

        # Login Form
        login_card = ft.Container(
            width=430,
            bgcolor=WHITE,
            padding=35,
            border_radius=16,

            content=ft.Column([

                ft.Image(
                    src="utm_logo.png",
                    width=160
                ),

                ft.Text(
                    "Admin Login",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color=MAROON
                ),

                ft.Text(
                    "UTM Campus Lost & Found",
                    color="#777777"
                ),

                email,
                password,
                message,

                ft.Button(
                    content="Login",
                    bgcolor=MAROON,
                    color=WHITE,
                    width=330,
                    height=45,
                    on_click=login
                )

            ],
                spacing=18,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )

        main_content.content = ft.Column(
            controls=[login_card],

            alignment=ft.MainAxisAlignment.CENTER,

            horizontal_alignment=ft.CrossAxisAlignment.CENTER,

            scroll=ft.ScrollMode.AUTO
        )

        update_sidebar()

    # ==============================
    # Page Navigation
    # ==============================

    def change_page(name):

        nonlocal selected_page

        # Prevent access before login
        if supabase is None:
            return

        selected_page = name

        if name == "Dashboard":

            controls = [

                ft.Text(
                    "Dashboard Overview",
                    size=28,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Text(
                    "Monitor lost and found activity "
                    "across UTM Kuala Lumpur.",
                    color="#777777"
                ),

                show_dashboard(supabase)
            ]

        elif name == "Reports":

            controls = [

                ft.Text(
                    "Reports",
                    size=28,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Text(
                    "Manage lost and found item reports."
                )
            ]

        else:

            controls = [

                ft.Text(
                    "Possible Matches",
                    size=28,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Text(
                    "Review possible matching items."
                )
            ]

        main_content.content = ft.Column(
            controls=controls,
            spacing=15,
            scroll=ft.ScrollMode.AUTO
        )

        update_sidebar()

        page.update()

    # ==============================
    # Logout
    # ==============================

    def logout(e):

        nonlocal supabase

        if supabase is not None:

            try:
                supabase.auth.sign_out()
            except Exception:
                pass

        supabase = None

        show_login()

        page.update()

    # ==============================
    # Start Application
    # ==============================

    show_login()

    page.add(
        ft.Row(
            controls=[
                sidebar,
                main_content
            ],
            spacing=0,
            expand=True,
            vertical_alignment=ft.CrossAxisAlignment.STRETCH
        )
    )


if __name__ == "__main__":

    ft.run(
        main,
        assets_dir=str(
            Path(__file__).parent / "assets"
        )
    )

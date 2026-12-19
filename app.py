
import flet as ft
from pathlib import Path

MAROON = "#800020"
SELECTED = "#A52A46"
WHITE = "#FFFFFF"


def main(page: ft.Page):
    page.title = "UTM Campus Lost & Found"
    page.padding = 0
    page.bgcolor = "#F6F7F9"

    # Main content
    title = ft.Text(
        "Dashboard Overview",
        size=28,
        weight=ft.FontWeight.BOLD,
        color="#222222"
    )

    description = ft.Text(
        "Monitor lost and found activity across UTM Kuala Lumpur.",
        color="#777777"
    )

    # Sidebar navigation
    selected_page = "Dashboard"
    buttons = {}

    def change_page(name):
        nonlocal selected_page
        selected_page = name

        title.value = name

        if name == "Dashboard":
            description.value = (
                "Monitor lost and found activity across UTM Kuala Lumpur."
            )
        elif name == "Reports":
            description.value = "Manage lost and found item reports."
        else:
            description.value = "Review possible matching items."

        for label, button in buttons.items():
            button.bgcolor = SELECTED if label == name else MAROON

        page.update()

    def nav_button(name, icon):
        button = ft.Button(
            content=ft.Text(name, color=WHITE, size=14),
            icon=icon,
            icon_color=WHITE,
            bgcolor=SELECTED if name == selected_page else MAROON,
            width=245,
            height=48,
            on_click=lambda e: change_page(name)
        )
        buttons[name] = button
        return button

    # Logo
    logo_path = Path(__file__).parent / "assets" / "utm_logo.png"

    if logo_path.exists():
        logo = ft.Image(
            src=str(logo_path),
            width=110,
            height=110,
            fit=ft.BoxFit.CONTAIN
        )
    else:
        logo = ft.Text(
            "UTM KL",
            size=28,
            weight=ft.FontWeight.BOLD,
            color=WHITE
        )

    sidebar = ft.Container(
        width=285,
        bgcolor=MAROON,
        padding=20,
        content=ft.Column(
            controls=[
                ft.Column(
                    controls=[
                        logo,
                        ft.Text(
                            "CAMPUS LOST & FOUND",
                            size=15,
                            weight=ft.FontWeight.BOLD,
                            color=WHITE
                        ),
                        ft.Text(
                            "MANAGEMENT SYSTEM",
                            size=11,
                            color="#F1D6DE"
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=8
                ),

                ft.Divider(color="#B86A80", height=30),

                nav_button("Dashboard", ft.Icons.DASHBOARD),
                nav_button("Reports", ft.Icons.DESCRIPTION),
                nav_button("Possible Matches", ft.Icons.SEARCH),

                ft.Container(expand=True),

                ft.Divider(color="#B86A80"),

                ft.Text(
                    "Campus Support",
                    color=WHITE,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Text(
                    "Need help with a report?",
                    color="#F1D6DE",
                    size=12
                ),
                ft.Text(
                    "Contact UTM Student Affairs",
                    color="#F1D6DE",
                    size=12
                )
            ],
            expand=True,
            spacing=8
        )
    )

    main_content = ft.Container(
        expand=True,
        padding=35,
        content=ft.Column(
            controls=[title, description],
            spacing=10
        )
    )

    page.add(
        ft.Row(
            controls=[sidebar, main_content],
            spacing=0,
            expand=True,
            vertical_alignment=ft.CrossAxisAlignment.STRETCH
        )
    )


ft.run(main)

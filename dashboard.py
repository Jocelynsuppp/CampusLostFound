
import flet as ft
from io import BytesIO
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.ticker import MaxNLocator

from database import get_items, get_matches


# ==============================
# Theme Colours
# ==============================

MAROON = "#800020"
WHITE = "#FFFFFF"
TEXT_GREY = "#777777"
GREEN = "#228B22"
GOLD = "#D99B42"
BLUE = "#7592C4"


# ==============================
# 1. Calculate Summary Statistics
# ==============================

def calculate_statistics(items, matches):

    total_lost = 0
    total_found = 0
    total_returned = 0
    possible_matches = 0

    for item in items:

        if item["report_type"] == "Lost":

            total_lost += 1

            if item["status"] == "Returned":
                total_returned += 1

        elif item["report_type"] == "Found":

            total_found += 1

    for match in matches:

        if match["match_status"] == "Pending":
            possible_matches += 1

    return (
        total_lost,
        total_found,
        total_returned,
        possible_matches
    )


# ==============================
# 2. Calculate Category Statistics
# ==============================

def calculate_categories(items):

    categories = {
        "Bags": [0, 0],
        "Electronics": [0, 0],
        "Bottles": [0, 0],
        "Cards": [0, 0],
        "Clothing": [0, 0],
        "Others": [0, 0]
    }

    for item in items:

        category = item["category"]

        if category not in categories:
            category = "Others"

        if item["report_type"] == "Lost":
            categories[category][0] += 1

        elif item["report_type"] == "Found":
            categories[category][1] += 1

    return categories


# ==============================
# 3. Calculate Status Statistics
# ==============================

def calculate_status(items):

    status_count = {
        "Lost": 0,
        "Unclaimed": 0,
        "Matched": 0,
        "Returned": 0
    }

    for item in items:

        status = item["status"]

        if status not in status_count:
            status_count[status] = 0

        status_count[status] += 1

    return status_count


# ==============================
# 4. Convert Figure to Image
# ==============================

def figure_to_image(fig):

    FigureCanvasAgg(fig)

    with BytesIO() as buffer:

        fig.savefig(
            buffer,
            format="png",
            dpi=150,
            bbox_inches="tight",
            facecolor=WHITE
        )

        return ft.Image(
            src=buffer.getvalue(),
            height=230,
            fit=ft.BoxFit.CONTAIN
        )


# ==============================
# 5. Items by Category Bar Chart
# ==============================

def create_bar_chart(items):

    categories = calculate_categories(items)

    labels = list(categories.keys())

    lost_values = []
    found_values = []

    for category in labels:

        lost_values.append(
            categories[category][0]
        )

        found_values.append(
            categories[category][1]
        )

    x = list(range(len(labels)))

    fig = Figure(figsize=(7, 3.5))
    ax = fig.subplots()

    ax.bar(
        [i - 0.18 for i in x],
        lost_values,
        width=0.36,
        color=MAROON,
        label="Lost"
    )

    ax.bar(
        [i + 0.18 for i in x],
        found_values,
        width=0.36,
        color="#D9A0AF",
        label="Found"
    )

    ax.set_xticks(x)

    ax.set_xticklabels(
        labels,
        fontsize=9
    )

    ax.set_ylabel(
        "Number of Reports",
        fontsize=10
    )

    ax.set_ylim(
        0,
        max(lost_values + found_values + [1]) + 1
    )

    ax.yaxis.set_major_locator(
        MaxNLocator(integer=True)
    )

    ax.legend(frameon=False)

    ax.grid(
        axis="y",
        alpha=0.15
    )

    ax.set_axisbelow(True)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()

    return figure_to_image(fig)


# ==============================
# 6. Report Status Donut Chart
# ==============================

def create_donut_chart(items):

    status_count = calculate_status(items)

    colors = {
        "Lost": MAROON,
        "Unclaimed": GOLD,
        "Matched": BLUE,
        "Returned": GREEN
    }

    labels = []
    values = []
    chart_colors = []

    for status, count in status_count.items():

        if count > 0:

            labels.append(status)
            values.append(count)

            chart_colors.append(
                colors.get(status, "#999999")
            )

    if sum(values) == 0:

        return ft.Container(
            height=230,
            content=ft.Column(
                controls=[
                    ft.Icon(
                        ft.Icons.PIE_CHART,
                        size=40,
                        color=TEXT_GREY
                    ),
                    ft.Text(
                        "No report data available",
                        color=TEXT_GREY
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )

    fig = Figure(figsize=(5, 3.5))
    ax = fig.subplots()

    wedges, _, _ = ax.pie(
        values,
        colors=chart_colors,
        autopct="%1.0f%%",
        startangle=90,
        wedgeprops={
            "width": 0.38,
            "edgecolor": WHITE
        },
        textprops={
            "fontsize": 10
        }
    )

    ax.text(
        0,
        0.08,
        str(sum(values)),
        ha="center",
        fontsize=23,
        fontweight="bold"
    )

    ax.text(
        0,
        -0.18,
        "Reports",
        ha="center",
        fontsize=10,
        color=TEXT_GREY
    )

    ax.legend(
        wedges,
        labels,
        loc="lower center",
        bbox_to_anchor=(0.5, -0.12),
        ncol=2,
        fontsize=9,
        frameon=False
    )

    fig.tight_layout()

    return figure_to_image(fig)


# ==============================
# 7. Recent Reports Table
# ==============================

def create_recent_reports(items):

    recent_items = sorted(
        items,
        key=lambda item: (
            item.get("created_at") or "",
            item.get("id") or 0
        ),
        reverse=True
    )[:5]

    if not recent_items:

        return ft.Text(
            "No recent reports available",
            color=TEXT_GREY
        )

    status_colors = {
        "Lost": MAROON,
        "Unclaimed": GOLD,
        "Matched": BLUE,
        "Returned": GREEN
    }

    rows = []

    for item in recent_items:

        status = item["status"]

        rows.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(
                        ft.Row([
                            ft.Image(
                                src=item["image_url"],
                                width=48,
                                height=48,
                                border_radius=6,
                                fit=ft.BoxFit.COVER,
                                error_content=ft.Icon(ft.Icons.IMAGE)
                            )
                            if item.get("image_url")
                            else ft.Container(
                                width=48,
                                height=48,
                                bgcolor="#F5F5F5",
                                border_radius=6,
                                content=ft.Icon(
                                    ft.Icons.IMAGE,
                                    color="#999999"
                                )
                            ),

                            ft.Text(item["item_name"])
                        ], spacing=12)
                    ),

                    ft.DataCell(
                        ft.Text(item["category"])
                    ),

                    ft.DataCell(
                        ft.Text(item["location"])
                    ),

                    ft.DataCell(
                        ft.Text(item["item_date"])
                    ),

                    ft.DataCell(
                        ft.Text(
                            status,
                            color=status_colors.get(
                                status,
                                TEXT_GREY
                            )
                        )
                    )
                ]
            )
        )

    table = ft.DataTable(
        data_row_min_height=65,
        data_row_max_height=65,
        columns=[
            ft.DataColumn(ft.Text("Item")),
            ft.DataColumn(ft.Text("Category")),
            ft.DataColumn(ft.Text("Location")),
            ft.DataColumn(ft.Text("Date")),
            ft.DataColumn(ft.Text("Status"))
        ],

        rows=rows,
        column_spacing=35
    )

    return ft.Row(
        controls=[table],
        scroll=ft.ScrollMode.AUTO
    )


# ==============================
# 8. Summary Indicator Card
# ==============================

def metric_card(title, value, icon, color):

    return ft.Container(
        expand=True,
        height=125,
        bgcolor=WHITE,
        border_radius=12,
        padding=18,

        content=ft.Row([

            ft.Container(
                width=38,
                height=38,
                bgcolor="#F4E8EC",
                border_radius=8,

                content=ft.Icon(
                    icon,
                    color=color,
                    size=22
                )
            ),

            ft.Column([
                ft.Text(
                    title,
                    color=TEXT_GREY,
                    size=12
                ),

                ft.Text(
                    str(value),
                    color=color,
                    size=30,
                    weight=ft.FontWeight.BOLD
                )

            ], expand=True, spacing=5)

        ],
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        )
    )


# ==============================
# 9. Chart Card
# ==============================

def chart_card(title, chart):

    return ft.Container(
        expand=True,
        height=325,
        bgcolor=WHITE,
        border_radius=12,
        padding=20,

        content=ft.Column([
            ft.Text(
                title,
                size=16,
                weight=ft.FontWeight.BOLD
            ),

            chart

        ],
            spacing=12,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH
        )
    )


# ==============================
# 10. Main Dashboard Function
# ==============================

def show_dashboard(supabase):

    dashboard = ft.Column(
        spacing=20,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH
    )

    def update_dashboard(e=None):

        try:

            items = get_items(supabase)
            matches = get_matches(supabase)

            lost, found, returned, possible = (
                calculate_statistics(items, matches)
            )

            dashboard.controls = [

                # Refresh Button
                ft.Row([
                    ft.Button(
                        content="Refresh",
                        icon=ft.Icons.REFRESH,
                        bgcolor=MAROON,
                        color=WHITE,
                        on_click=update_dashboard
                    )
                ],
                    alignment=ft.MainAxisAlignment.END
                ),

                # Four Summary Indicators
                ft.Row([
                    metric_card(
                        "Total Lost",
                        lost,
                        ft.Icons.SEARCH,
                        MAROON
                    ),

                    metric_card(
                        "Total Found",
                        found,
                        ft.Icons.INVENTORY_2,
                        GOLD
                    ),

                    metric_card(
                        "Successfully Returned",
                        returned,
                        ft.Icons.CHECK_CIRCLE,
                        GREEN
                    ),

                    metric_card(
                        "Possible Matches",
                        possible,
                        ft.Icons.COMPARE_ARROWS,
                        BLUE
                    )
                ],
                    height=125,
                    spacing=15,
                    vertical_alignment=ft.CrossAxisAlignment.START
                ),

                # Bar Chart and Donut Chart
                ft.Row([
                    chart_card(
                        "Items by Category",
                        create_bar_chart(items)
                    ),

                    chart_card(
                        "Report Status Distribution",
                        create_donut_chart(items)
                    )
                ],
                    height=325,
                    spacing=15,
                    vertical_alignment=ft.CrossAxisAlignment.START
                ),

                # Recent Reports
                ft.Container(
                    bgcolor=WHITE,
                    border_radius=12,
                    padding=20,

                    content=ft.Column([
                        ft.Text(
                            "Recent Reports",
                            size=18,
                            weight=ft.FontWeight.BOLD
                        ),

                        create_recent_reports(items)
                    ],
                        spacing=15
                    )
                )
            ]

        except Exception as error:

            print("Dashboard error:", type(error).__name__)

            dashboard.controls = [

                ft.Text(
                    "Unable to load dashboard data.",
                    color="red"
                ),

                ft.Button(
                    content="Try Again",
                    on_click=update_dashboard
                )
            ]

        if e is not None:
            dashboard.update()

    update_dashboard()

    return dashboard
